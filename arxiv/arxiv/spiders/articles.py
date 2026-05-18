import re

import scrapy


class ArxivItem(scrapy.Item):
    id = scrapy.Field()
    title = scrapy.Field()
    text = scrapy.Field()


class ArticlesSpider(scrapy.Spider):
    name = "articles"
    allowed_domains = ["arxiv.org"]
    start_urls = ["https://arxiv.org/list/cs.CV/recent"]

    MAX_ARTICLES = 50

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._count = 0

    def parse(self, response):
        for html_link in response.css('a[href*="/html/"]'):
            if self.MAX_ARTICLES and self._count >= self.MAX_ARTICLES:
                return

            url = response.urljoin(html_link.attrib["href"])
            self._count += 1
            yield scrapy.Request(url, callback=self.parse_article)

        current_skip = self._extract_skip(response.url) or 0

        for href in response.css('a[href*="skip="]::attr(href)').getall():
            skip_val = self._extract_skip(href)
            if skip_val is not None and skip_val > current_skip:
                if self.MAX_ARTICLES and self._count >= self.MAX_ARTICLES:
                    return
                yield response.follow(href, callback=self.parse)
                break

    @staticmethod
    def parse_article(response):
        id_match = re.search(r"/html/(\d{4}\.\d+)", response.url)
        arxiv_id = id_match.group(1) if id_match else response.url

        title = (
            response.css("h1.ltx_title::text").get()
            or response.css("h1::text").get()
            or ""
        ).strip()

        text_parts = []

        abstract = response.css(
            "div.ltx_abstract p::text, div.ltx_abstract p *::text"
        ).getall()
        if abstract:
            text_parts.append("Abstract: " + " ".join(abstract).strip())

        for para in response.css("div.ltx_para"):
            para_text = " ".join(para.css("::text").getall()).strip()
            if para_text:
                text_parts.append(para_text)

        item = ArxivItem()
        item["id"] = arxiv_id
        item["title"] = title
        item["text"] = "\n\n".join(text_parts)
        yield item

    @staticmethod
    def _extract_skip(url: str) -> int | None:
        match = re.search(r"skip=(\d+)", url)
        return int(match.group(1)) if match else None