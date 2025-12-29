import json
import feedparser
import ssl
from rssreader import get_rss_data

def save_rss_as_json(url, filename="data.json"):
    feed = feedparser.parse(url)
    results = [{"title": e.title, "link": e.link} for e in feed.entries]
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=4)

def showinlist(rss_url):
    data = get_rss_data(rss_url)
    # Now you can easily loop through it
    for news in data:
        # print(f"Processing: {news['title']}")
        print(f"link: {news['link']}")

if __name__ == "__main__":
    rss_url = "https://eghtesaad24.ir/fa/rss/12"
    # save_rss_as_json(rss_url,"headlines.txt")
    showinlist(rss_url)
