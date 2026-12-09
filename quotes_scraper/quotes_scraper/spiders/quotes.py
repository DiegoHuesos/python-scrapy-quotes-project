import scrapy


class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = ["https://quotes.toscrape.com/"]
    custom_settings = {
        "FEEDS": {"quotes.json": {"format": "json", "encoding": "utf-8", "overwrite": True}}
    }

    def parse(self, response):
        title = response.xpath("//h1/a/text()").get()
        top_tags = response.css(".tags-box .tag-item a::text").getall()
        top = getattr(self, "top", None)
        if top is not None:
            top_tags = top_tags[:max(0, int(top))]

        yield {"title": title, "top_tags": top_tags}
        yield from self.parse_only_quotes(response, [])

    def parse_only_quotes(self, response, quotes):
        quotes.extend(response.css("span.text[itemprop='text']::text").getall())
        next_page = response.css("ul.pager li.next a::attr(href)").get()
        if next_page:
            yield response.follow(
                next_page, callback=self.parse_only_quotes, cb_kwargs={"quotes": quotes}
            )
        else:
            yield {"quotes": quotes}
