import os
from dotenv import load_dotenv
from login import WordPressAuth
from newsreader import run_crawler
from emptyOldNews import empty_news_folder # Added for full automation

def get_or_create_category(wp, category_slug):
    """
    Finds a category by its SLUG (URL name). 
    This is more accurate than searching by name.
    """
    endpoint = f"{wp.api_url}/categories"
    
    # 1. Search exactly for the slug 'news'
    params = {'slug': category_slug}
    response = wp.session.get(endpoint, params=params, auth=wp.auth)
    
    if response.status_code == 200:
        categories = response.json()
        if categories:
            # If found, return the ID of the existing category
            print(f"📂 Found existing category: '{categories[0]['name']}' (ID: {categories[0]['id']})")
            return categories[0]['id']

    # 2. If not found, create it
    print(f"🆕 Category '{category_slug}' not found. Creating it...")
    data = {
        'name': category_slug.capitalize(), 
        'slug': category_slug
    }
    res = wp.session.post(endpoint, json=data, auth=wp.auth)
    return res.json().get('id')

def process_and_upload():
    # --- STEP 0: CLEAN OLD FILES ---
    # Optional: empty_news_folder() 

    # --- STEP 1: RUN THE CRAWLER ---
    print("🚀 Step 1: Running news crawler...")
    run_crawler()

    # --- STEP 2: SETUP & AUTHENTICATION ---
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
        print("❌ Login failed.")
        return

    # Using the SLUG 'news' ensures we use the existing category
    cat_id = get_or_create_category(wp, "news")

    # --- STEP 3: PROCESS FILES & UPLOAD ---
    if not os.path.exists(folder):
        print("⚠️ Folder not found.")
        return

    files = [f for f in os.listdir(folder) if f.endswith(".txt")]
    for filename in files:
        file_path = os.path.join(folder, filename)
        
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            if len(lines) < 3: continue

            source_url = lines[0].replace("SOURCE URL: ", "").strip()
            content_body = "".join(lines[3:]).strip() 
            post_title = filename.replace(".txt", "")

            post_payload = {
                'title': post_title,
                'content': content_body + f'\n\n<p><strong>منبع:</strong> <a href="{source_url}">{source_url}</a></p>',
                'status': 'publish',
                'categories': [cat_id],
                'slug': post_title 
            }

            response = wp.session.post(f"{wp.api_url}/posts", json=post_payload, auth=wp.auth)

            if response.status_code == 201:
                print(f"✨ Published: {post_title}")
                os.remove(file_path) # Recommended to prevent re-posting
            else:
                print(f"❌ Error {response.status_code} for {post_title}")

    wp.logout()
    print("🔒 Finished.")

if __name__ == "__main__":
    process_and_upload()