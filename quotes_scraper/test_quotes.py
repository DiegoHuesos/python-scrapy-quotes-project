import unittest

from scrapy.http import HtmlResponse

from quotes_scraper.spiders.quotes import QuotesSpider


def page(quote, next_page=""):
    return HtmlResponse(
        url="https://quotes.toscrape.com/page/1/",
        body=f"""
        <h1><a>Quotes to Scrape</a></h1>
        <div class="tags-box"><span class="tag-item"><a>life</a></span>
        <span class="tag-item"><a>humor</a></span></div>
        <span class="text" itemprop="text">{quote}</span>
        <ul class="pager">{next_page}</ul>
        """,
        encoding="utf-8",
    )


class QuotesSpiderTests(unittest.TestCase):
    def test_single_page_exports_metadata_and_quotes(self):
        self.assertEqual(
            [
                {"title": "Quotes to Scrape", "top_tags": ["life", "humor"]},
                {"quotes": ["First quote"]},
            ],
            list(QuotesSpider().parse(page("First quote"))),
        )

    def test_pagination_follows_relative_link_and_combines_quotes(self):
        spider = QuotesSpider()
        metadata, request = spider.parse(
            page("First quote", '<li class="next"><a href="../2/">Next</a></li>')
        )
        self.assertEqual(["life", "humor"], metadata["top_tags"])
        self.assertEqual("https://quotes.toscrape.com/page/2/", request.url)
        self.assertEqual(
            [{"quotes": ["First quote", "Second quote"]}],
            list(request.callback(page("Second quote"), **request.cb_kwargs)),
        )

    def test_top_caps_tags_without_limiting_quotes(self):
        metadata, quotes = QuotesSpider(top="1").parse(page("First quote"))
        self.assertEqual(["life"], metadata["top_tags"])
        self.assertEqual({"quotes": ["First quote"]}, quotes)


if __name__ == "__main__":
    unittest.main()
