import os
import json
from dotenv import load_dotenv
from login import WordPressAuth
from newsreader import run_crawler
from emptyOldNews import empty_news_folder

def get_or_create_category(wp, category_slug):
    """Checks for a category by slug. Returns ID if found, creates it if not."""
    endpoint = f"{wp.api_url}/categories"
    params = {'slug': category_slug}
    response = wp.session.get(endpoint, params=params, auth=wp.auth)
    
    if response.status_code == 200:
        categories = response.json()
        if categories:
            print(f"📂 Category Found: '{categories[0]['name']}' (ID: {categories[0]['id']})")
            return categories[0]['id']

    print(f"🆕 Creating Category: '{category_slug}'")
    data = {'name': category_slug.capitalize(), 'slug': category_slug}
    res = wp.session.post(endpoint, json=data, auth=wp.auth)
    return res.json().get('id')

def post_exists_on_wordpress(wp, slug):
    """Queries WordPress API to see if a post with this slug already exists."""
    endpoint = f"{wp.api_url}/posts"
    # We filter by slug which is unique in WordPress
    params = {'slug': slug, 'status': 'publish,draft,pending,future'}
    response = wp.session.get(endpoint, params=params, auth=wp.auth)
    
    if response.status_code == 200:
        posts = response.json()
        return len(posts) > 0
    return False

def process_and_upload():
    # --- STEP 1: CRAWL NEWS ---
    # This runs your Scrapy spider and generates the .txt and .json files
    print("🚀 Step 1: Running news crawler...")
    run_crawler()

    # --- STEP 2: SETUP & AUTH ---
    load_dotenv()
    url = os.getenv("WORDPRESS_URL")
    user = os.getenv("WORDPRESS_USERNAME")
    pwd = os.getenv("WORDPRESS_PASSWORD")
    folder = 'my_real_news'

    if not all([url, user, pwd]):
        print("❌ Error: Missing credentials in .env file.")
        return

    wp = WordPressAuth(url)
    print(f"🔑 Step 2: Logging into {url}...")
    
    if wp.login(user, pwd) is not True:
        print("❌ Login failed. Verify credentials.")
        return

    cat_id = get_or_create_category(wp, "news")

    # --- STEP 3: PROCESS & SYNC ---
    if not os.path.exists(folder):
        print("⚠️ News folder not found.")
        return

    # List all .txt files (ignoring the .json headlines file)
    files = [f for f in os.listdir(folder) if f.endswith(".txt")]
    print(f"📂 Found {len(files)} potential articles to check.")

    for filename in files:
        file_path = os.path.join(folder, filename)
        post_title = filename.replace(".txt", "")

        # A. DUPLICATE CHECK
        # We check the slug against WordPress before reading the file
        if post_exists_on_wordpress(wp, post_title):
            print(f"⏭️  Skipping: '{post_title}' (Already on site)")
            os.remove(file_path) # Remove local copy to keep folder clean
            continue

        # B. READ CONTENT
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if len(lines) < 3:
                continue

            source_url = lines[0].replace("SOURCE URL: ", "").strip()
            # Start from index 3 to skip Source and Separator
            content_body = "".join(lines[3:]).strip() 

            # C. PREPARE PAYLOAD
            post_payload = {
                'title': post_title,
                'content': content_body + f'\n\n<p><strong>منبع:</strong> <a href="{source_url}">{source_url}</a></p>',
                'status': 'publish',
                'categories': [cat_id],
                'slug': post_title 
            }

            # D. UPLOAD
            response = wp.session.post(f"{wp.api_url}/posts", json=post_payload, auth=wp.auth)

            if response.status_code == 201:
                print(f"✨ Published: {post_title}")
                os.remove(file_path) # Clean up after success
            else:
                print(f"❌ Failed to post '{post_title}': {response.status_code}")

    # --- STEP 4: CLEANUP ---
    wp.logout()
    print("🔒 Logout complete. All new news synced.")

if __name__ == "__main__":
    process_and_upload()