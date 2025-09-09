import scrapy


class LightsSpider(scrapy.Spider):
    name = "lights"
    allowed_domains = ["divan.ru"]
    start_urls = ["https://www.divan.ru/category/svet"]

    def parse(self, response):
        # Каждый товар на странице
        for product in response.css("div.lsooF"):
            yield {
                "name": product.css("div.lsooF-title::text").get(),
                "price": product.css("span.ui-LD-ZU.KIkOH::text").get(),
                "link": response.urljoin(product.css("a::attr(href)").get())
            }

        # Пагинация
        next_page = response.css("a[data-testid='pagination-forward']::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
