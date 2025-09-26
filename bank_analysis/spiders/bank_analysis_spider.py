import scrapy
import pandas as pd
from io import StringIO
import logging
logging.getLogger('scrapy').setLevel(logging.WARNING)


class BankAnalysisSpiderSpider(scrapy.Spider):
    name = "bank_analysis_spider"
    allowed_domains = ["analizbankov.ru"]
    start_urls = ["https://analizbankov.ru/bank.php?Cat=indikators"]

    

    def parse(self, response):
        urls = response.css("td a::attr(href)").getall()
        for url in urls:
            # if "NarushH" in url:
            #     yield response.follow(url, self.parse_bank_narush)
            # # if "indikatory" in url:
            # #     yield response.follow(url, self.parse_bank_indicators)
            # if "problemnye_banki" in url:
            #     yield response.follow(url, self.parse_bank_problematic)
            if "indikatory" in url:
                print(url)
                yield response.follow(url, self.parse_bank_indicators)

    bank_details = []


    def parse_bank_narush(self, response):
        # Extract data from the bank page
        # table_df = pd.read_html(StringIO(response.text), header=0)[0]
        # table["original_url"] = response.url
        tables_sel = response.css("table#table_banki")
        table_titles = response.css("h2::text").getall()

        for table_sel, title in zip(tables_sel, table_titles):
            regns = table_sel.css("img::attr(alt)").getall()
            regns = [
                r for r in regns if not r == "График"
            ]
            bank_hrefs = table_sel.css("img+a::attr(href)").getall()
            bank_names = table_sel.css("img+a::text").getall()
            # 4th td contains norm 
            norms_breached = table_sel.css("td:nth-child(4)::text").getall()
            norms_breached = [
                n.strip() for n in norms_breached if not "Норматив" in n.strip() and not "Сколько раз" in n.strip()
            ]

            # save as dict
            table = {
                "table_title": title,
                "names": bank_names,
                "hrefs": bank_hrefs,
                "norms_breached": norms_breached,
                "regns": regns, 
            }
            yield table

        bank_links = response.css("td img+a::attr(href)").getall()
        for link in bank_links:
            yield response.follow(link, self.save_bank_details)

    def parse_bank_indicators(self, response):
        # Extract data from the bank page
        # table = pd.read_html(StringIO(response.text), header=0)[0]
        # table["original_url"] = response.url
        tables_sel = response.css("table#table_banki")
        date = response.css("div#header > h1::text").get().replace("Экспертные показатели-индикаторы проблемных банков на дату ", "").strip()
        table_titles = response.css("h3::text").getall()
        page_title = response.css("h1::text").get().strip()
        for table_sel, title in zip(tables_sel, table_titles):
            regns = table_sel.css("img::attr(alt)").getall()
            bank_hrefs = table_sel.css("img+a::attr(href)").getall()
            bank_names = table_sel.css("img+a::text").getall()
            table_columns = table_sel.css("tr.thead > td::text").getall()
            table_columns = [head.strip().replace("&nbsp", "") for head in table_columns]
            values = table_sel.css("font[color='darkred']::text").getall()
            bank_links = table_sel.css("img+a::attr(href)").getall()
            regns = table_sel.css("img::attr(alt)").getall()
            regns = [
                r for r in regns if not r == "График"
            ]
            
            table = {
                "page_title": page_title,
                "table_title": title,
                "bank_names": bank_names,
                "hrefs": bank_hrefs,
                "values": values,
                "regns": regns
            }
            yield table

            for link in bank_links:
                yield response.follow(link, self.save_bank_details)


    def parse_bank_problematic(self, response):
        # Extract data from the bank page
        # table = pd.read_html(StringIO(response.text), header=0)[0]
        # table["original_url"] = response.url
        tables_sel = response.css("table#table_banki")
        date = response.css("div#header > h1::text").get().replace("Экспертные показатели-индикаторы проблемных банков на дату ", "").strip()
        table_titles = response.css("h3::text").getall()
        page_title = response.css("h1::text").get().strip()
        for table_sel, title in zip(tables_sel, table_titles):
            regns = table_sel.css("img::attr(alt)").getall()
            bank_hrefs = table_sel.css("img+a::attr(href)").getall()
            bank_names = table_sel.css("img+a::text").getall()
            table_columns = table_sel.css("tr.thead > td::text").getall()
            table_columns = [head.strip().replace("&nbsp", "") for head in table_columns]
            values = table_sel.css("font[color='darkred']::text").getall()
            bank_links = table_sel.css("img+a::attr(href)").getall()
            regns = table_sel.css("img::attr(alt)").getall()
            
            table = {
                "page_title": page_title,
                "table_title": title,
                "bank_names": bank_names,
                "hrefs": bank_hrefs,
                "values": values,
                "regns": regns
            }
            yield table

            for link in bank_links:
                yield response.follow(link, self.save_bank_details)

    def save_bank_details(self, response):
        table = pd.read_html(StringIO(response.text), header=None)[-1].set_index(0).transpose()
        self.bank_details.append(table)

    def closed(self, reason):
        # if self.narush:
        #     narush_df = pd.concat(self.narush, ignore_index=True)
        #     narush_df.to_csv("narush.csv", index=False)
        # # if self.indicators:
        # #     indicators_df = pd.concat(self.indicators, ignore_index=True)
        # #     indicators_df.to_csv("indicators.csv", index=False)
        # if self.problematic:
        #     problematic_df = pd.concat(self.problematic, ignore_index=True)
        #     problematic_df.to_csv("problematic.csv", index=False)
        if self.bank_details:
            bank_details_df = pd.concat(self.bank_details, ignore_index=True)
            bank_details_df.to_csv("bank_details.csv", index=False)
