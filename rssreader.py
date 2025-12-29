import feedparser
import ssl

# Bypass SSL certificate errors for specific network environments
if hasattr(ssl, '_create_unverified_context'):
    ssl._create_default_https_context = ssl._create_unverified_context

def read_eghtesaad_rss(url):
    # 1. Parse the RSS feed from the URL
    print(f"Fetching feed from: {url}...")
    feed = feedparser.parse(url)

    # 2. Check for potential parsing errors (Bozo mode)
    if feed.bozo:
        print("Warning: There was a potential issue parsing this feed.")

    # 3. Print Feed Information
    print(f"\nFeed Title: {feed.feed.get('title', 'N/A')}")
    print(f"Feed Description: {feed.feed.get('description', 'N/A')}")
    print("-" * 50)

    # 4. Iterate through entries
    for entry in feed.entries:
        title = entry.get('title', 'No Title')
        link = entry.get('link', 'No Link')
        published = entry.get('published', 'No Date')
        
        print(f"Title: {title}")
        print(f"Published: {published}")
        print(f"Link: {link}")
        print("-" * 30)

def save_rss_to_file(url, filename="headlines.txt"):
    print(f"Fetching feed and saving to {filename}...")
    
    # Parse the RSS feed
    feed = feedparser.parse(url)
    
    try:
        # Open file with utf-8 encoding to support Persian characters
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"RSS FEED: {feed.feed.get('title', 'Eghtesaad24')}\n")
            file.write("=" * 50 + "\n\n")
            
            for entry in feed.entries:
                title = entry.get('title', 'No Title')
                link = entry.get('link', 'No Link')
                published = entry.get('published', 'No Date')
                
                # Write data to the text file
                file.write(f"Title: {title}\n")
                file.write(f"Date:  {published}\n")
                file.write(f"Link:  {link}\n")
                file.write("-" * 30 + "\n")
                
        print("✅ Success! Check headlines.txt in your folder.")
        
    except Exception as e:
        print(f"❌ Error saving to file: {e}")


def get_rss_data(url):
    feed = feedparser.parse(url)
    results = []
    
    for entry in feed.entries:
        # Create a dictionary for each news item
        item = {
            "title": entry.get('title'),
            "link": entry.get('link'),
            "date": entry.get('published')
        }
        results.append(item)
    
    return results  # This returns the "array"

if __name__ == "__main__":
    rss_url = "https://eghtesaad24.ir/fa/rss/12"
    # read_eghtesaad_rss(rss_url)
    save_rss_to_file(rss_url)