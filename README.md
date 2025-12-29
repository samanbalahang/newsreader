# 📰 RSS to WordPress Automated Publisher

A Python-based automation tool that monitors RSS feeds, scrapes full article content using **Scrapy**, and publishes them directly to a **WordPress** site via the REST API. It includes built-in duplicate detection to ensure the same news is never posted twice.

## ✨ Features

* **RSS Monitoring**: Automatically parses feeds for the latest headlines.
* **Deep Scraping**: Uses Scrapy to extract full article bodies, not just the RSS snippet.
* **Smart Duplicate Prevention**:
* **Local History**: Tracks processed links in a `headlines.json` file.
* **Live Site Sync**: Queries the WordPress API by `slug` before posting to ensure the site stays clean even if local data is lost.


* **Auto-Categorization**: Automatically creates or assigns posts to a "News" category.
* **Clean-up**: Automatically removes temporary text files after a successful upload.

---

## 🚀 Getting Started

### 1. Prerequisites

* Python 3.8+
* A WordPress site with **Application Passwords** enabled (Found under *Users > Profile*).

### 2. Installation

Clone the repository and install the required dependencies:

```bash
git clone https://github.com/yourusername/rss-wp-automation.git
cd rss-wp-automation
pip install -r requirements.txt

```

### 3. Configuration

Create a `.env` file in the root directory and add your WordPress credentials:

```env
WORDPRESS_URL=https://your-site.com
WORDPRESS_USERNAME=your_admin_user
WORDPRESS_PASSWORD=xxxx xxxx xxxx xxxx xxxx

```

---

## 🛠️ Project Structure

| File | Description |
| --- | --- |
| `final.py` | The main entry point. Orchestrates crawling and uploading. |
| `newsreader.py` | Contains the Scrapy Spider and RSS logic. |
| `login.py` | Handles WordPress REST API authentication. |
| `headlines.json` | Local database of previously crawled links. |
| `my_real_news/` | Temporary folder where scraped articles are stored as `.txt`. |

---

## 📖 How to Use

Simply run the master script to start the cycle:

```bash
python final.py

```

### The Workflow:

1. **Crawl**: The script checks the RSS feed against `headlines.json`.
2. **Scrape**: New links are sent to the Scrapy engine to pull full text.
3. **Verify**: `final.py` checks the live WordPress site to see if the title/slug already exists.
4. **Post**: New content is uploaded and the local `.txt` file is deleted.

---

## 🤝 Contributing

Feel free to fork this project and submit Pull Requests. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License

[MIT](https://choosealicense.com/licenses/mit/)

---

Would you like me to help you generate a **`requirements.txt`** file to go along with this README?

[WordPress REST API tutorial for beginners](https://www.google.com/search?q=https://www.youtube.com/watch%3Fv%3DFpTj9zR5BvI)

This video provides a solid foundation for understanding how the WordPress REST API works, which is the core technology used in your project for automated posting.