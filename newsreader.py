import os
import feedparser
import scrapy
from scrapy.crawler import CrawlerProcess
from urllib.parse import quote_plus
from urllib.parse import unquote
import ssl
from readrss import save_rss_as_json

# 1. Handle SSL for RSS fetching
if hasattr(ssl, '_create_unverified_context'):
    ssl._create_default_https_context = ssl._create_unverified_context

# 2. Define the Scrapy Spider
class NewsSpider(scrapy.Spider):
    name = 'news_spider'
    
    def __init__(self, urls=None, folder='my_real_news', *args, **kwargs):
        super(NewsSpider, self).__init__(*args, **kwargs)
        self.start_urls = urls
        self.folder = folder
        
        # Create folder if it doesn't exist
        if not os.path.exists(self.folder):
            os.makedirs(self.folder)

    def parse(self, response):
        # 1. Clean the URL to make a safe filename
        decoded_url = unquote(response.url)
        raw_filename = decoded_url.split("/")[-1] or "index"
        safe_filename = raw_filename.replace("?", "").replace(":", "").replace("/", "")
        if not safe_filename.endswith(".txt"):
            safe_filename += ".txt"
        
        file_path = os.path.join(self.folder, safe_filename)

        # 2. Precise CSS Selector
        # This targets h1-h6, p, a, ul, and li inside <div class="body row">
        content_selector = '.body.row h1, .body.row h2, .body.row h3, ' \
                           '.body.row h4, .body.row h5, .body.row h6, ' \
                           '.body.row p, .body.row a, .body.row ul, .body.row li'
        
        # Extract text while ignoring iframes, scripts, and other divs
        content_elements = response.css(content_selector).getall()
        
        # Use Scrapy's Selector to clean the HTML tags out, leaving only text
        clean_text = []
        for html_snippet in content_elements:
            # Convert HTML snippet back to text
            text = scrapy.Selector(text=html_snippet).xpath('//text()').get()
            if text and text.strip():
                clean_text.append(text.strip())

        # 3. Save to File
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"SOURCE URL: {response.url}\n")
            f.write("=" * 50 + "\n\n")
            f.write("\n\n".join(clean_text))
        
        self.log(f'Successfully extracted and saved: {safe_filename}')

# 3. Execution Script
def run_crawler():
    # Get links from RSS
    rss_url = "https://eghtesaad24.ir/fa/rss/12"
    feed = feedparser.parse(rss_url)
    links = [entry.link for entry in feed.entries]

    if not links:
        print("No links found in RSS.")
        return

    # Initialize and run Scrapy
    process = CrawlerProcess({
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'LOG_LEVEL': 'INFO'
    })

    process.crawl(NewsSpider, urls=links)
    process.start()

if __name__ == "__main__":
    run_crawler()