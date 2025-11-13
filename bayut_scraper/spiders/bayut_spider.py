import scrapy


class BayutSpider(scrapy.Spider):
    name = "bayut" 
    allowed_domains = ["bayut.eg"]
    start_urls = ["https://www.bayut.eg/en/egypt/properties-for-sale/"]

    def parse(self, response):
        """
        Parse listing pages:
        - Collect all property detail links
        - Follow each link to parse_property() (we’ll write that later)
        - Go to next page if exists
        """
        property_links = response.xpath('//a[contains(@href, "/property/details")]/@href').getall()
        for link in property_links:
            full_url = response.urljoin(link)
            yield {"property_url": full_url}   

        next_page = response.xpath('//a[@title="Next"]/@href').get()
        if next_page:
            next_page_url = response.urljoin(next_page)
            yield scrapy.Request(url=next_page_url, callback=self.parse)
