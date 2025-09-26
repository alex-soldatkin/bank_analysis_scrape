import scrapy
import pandas as pd
from io import StringIO
import logging
logging.getLogger('scrapy').setLevel(logging.WARNING)


class BankAnalysisSpiderSpider(scrapy.Spider):
    name = "bank_details_spider"
    allowed_domains = ["analizbankov.ru"]
    start_urls = ["https://analizbankov.ru/bank.php?BankGroup=1"]

    def parse(self, response):
        urls = response.css("ul.block_list a::attr(href)").getall()
        urls = [url for url in urls if "Bank" in url]
        for url in urls:
            yield response.follow(url, self.parse_bank_links)

    def parse_bank_links(self, response):
        links = response.css("li img+a::attr(href)").getall()
        for link in links:
            yield response.follow(link, self.parse_bank_details)

    def parse_bank_details(self, response):
        table = (pd.read_html(StringIO(response.text), header=None)[-1]
                    .set_index(0).transpose()
                    .to_dict(orient="records")[0]
                )
        table["original_url"] = response.url
        yield table

