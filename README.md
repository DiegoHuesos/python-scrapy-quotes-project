# Scrapy Quotes Spider

A Python coursework project that crawls [Quotes to Scrape](https://quotes.toscrape.com/), follows the site's pagination, and exports quote text and popular tags to JSON.

## What is a spider?

A **spider** is a Python class that tells Scrapy where to start, which links to follow, and which data to extract. In this project, the [quotes spider](quotes_scraper/quotes_scraper/spiders/quotes.py) selects quote text and popular tags and tells Scrapy to follow the next-page link.

**Scrapy** is the Python web crawling framework. It schedules and downloads pages, passes the responses to the spider, and writes the returned data to JSON.

The companion [Python news scraper](https://github.com/DiegoHuesos/python-news-scraper-project) fetches articles with Requests and extracts fields with lxml and XPath. Its Python script coordinates the requests and writes one UTF-8 text file per article.

## Run on Windows

Use Python 3.13 and PowerShell. From the repository root:

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Set-Location quotes_scraper
..\.venv\Scripts\python.exe -m scrapy crawl quotes
~~~

The spider writes `quotes.json` in the current directory and replaces it on each run. The JSON includes one record for the page title and popular tags, and one record containing the quote text from all pages. Add `-a top=3` to the crawl command to keep only three tags. This option leaves the quote count unchanged.

## Test offline

From the `quotes_scraper` directory, run:

~~~powershell
..\.venv\Scripts\python.exe -m unittest -v
~~~

The checks use fictional HTML to verify extraction, relative pagination links, and JSON record contents for a single-page crawl and a paginated crawl.

[MIT license](LICENSE)
