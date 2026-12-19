"""
Scrapy (Production Web Crawling & Scraping Framework) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & CLI Commands, Minimal Standalone Spider,
CSS & XPath Selectors, Pagination & Following Links, Items & ItemLoaders,
Item Pipelines (Cleaning / Deduplicating / Saving), Key `settings.py` Options,
Running a Spider Programmatically (`CrawlerProcess`), and Useful Debugging Tips.

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks that require the `scrapy` package or network access are commented
out so the file passes syntax checks cleanly and stays safe to keep alongside
your projects.
"""

# =============================================================================
# 1. INSTALLATION & ESSENTIAL CLI COMMANDS
# =============================================================================
# Install: pip install -U scrapy
#
# Common terminal commands:
#   scrapy startproject myproject              # Create full project scaffold
#   cd myproject
#   scrapy genspider assets example.com        # Generate a new spider template
#   scrapy crawl assets                        # Run spider
#   scrapy crawl assets -O out.json            # Run & overwrite JSON (-o appends)
#   scrapy crawl assets -O out.csv             # Also supports .jsonl, .xml
#   scrapy shell "https://example.com"         # Interactive selector testing!
#   scrapy list                                # List all spiders in project


# =============================================================================
# 2. MINIMAL STANDALONE SPIDER (Run via `scrapy runspider spider.py -O out.json`)
# =============================================================================
# import scrapy

# class AssetsSpider(scrapy.Spider):
#     name = "assets"
#     allowed_domains = ["example.com"]
#     start_urls = ["https://example.com/assets"]
#
#     def parse(self, response):
#         for card in response.css("div.card"):
#             yield {
#                 "id": card.attrib.get("data-id"),
#                 "title": card.css("h2.title::text").get(default="").strip(),
#                 "temp": card.css("span.temp::text").get(),
#                 "url": response.urljoin(card.css("a::attr(href)").get()),
#             }


# =============================================================================
# 3. SELECTORS: CSS & XPATH (Built on Parsel)
# =============================================================================
# Inside `parse(self, response)`:
#
# --- A. CSS Selectors (concise & readable) ---
# title = response.css("h2.title::text").get()                  # First match (or None)
# all_titles = response.css("h2.title::text").getall()          # List of all matches
# href = response.css("a.link::attr(href)").get()               # Attribute value
# first_num = response.css("span.temp::text").re_first(r"\d+")  # Regex extraction
#
# --- B. XPath Selectors (powerful for text matching & upward navigation) ---
# title_x = response.xpath("//div[@class='card']/h2/text()").get()
# by_text = response.xpath("//a[contains(text(), 'Details')]/@href").get()
# parent_div = response.xpath("//h2[text()='Pump P-101']/parent::div")


# =============================================================================
# 4. PAGINATION & FOLLOWING LINKS (`response.follow`)
# =============================================================================
# import scrapy

# class PaginatedSpider(scrapy.Spider):
#     name = "paginated"
#     start_urls = ["https://example.com/catalog?page=1"]
#
#     def parse(self, response):
#         # 1. Follow detail page links with a dedicated callback
#         for href in response.css("a.item-link::attr(href)").getall():
#             yield response.follow(href, callback=self.parse_detail, cb_kwargs={"source": response.url})
#
#         # 2. Follow "Next" pagination button
#         next_page = response.css("a.next::attr(href)").get()
#         if next_page:
#             yield response.follow(next_page, callback=self.parse)
#
#     def parse_detail(self, response, source):
#         yield {
#             "source_page": source,
#             "url": response.url,
#             "name": response.css("h1::text").get(default="").strip(),
#         }


# =============================================================================
# 5. ITEMS & `ItemLoader` (Structured Schema & Input/Output Cleaning)
# =============================================================================
# import scrapy
# from itemloaders.processors import TakeFirst, MapCompose

# def clean_text(value: str) -> str:
#     return value.strip()

# class AssetItem(scrapy.Item):
#     tag = scrapy.Field(
#         input_processor=MapCompose(clean_text),
#         output_processor=TakeFirst(),
#     )
#     temp_c = scrapy.Field(
#         input_processor=MapCompose(clean_text, lambda v: float(v.replace("C", "").strip())),
#         output_processor=TakeFirst(),
#     )

# Inside `parse(self, response)`:
# from scrapy.loader import ItemLoader
# loader = ItemLoader(item=AssetItem(), selector=card)
# loader.add_css("tag", "h2.title::text")
# loader.add_css("temp_c", "span.temp::text")
# yield loader.load_item()


# =============================================================================
# 6. ITEM PIPELINES (`pipelines.py` — Deduplication, Validation, Storage)
# =============================================================================
# from scrapy.exceptions import DropItem

# class DeduplicatePipeline:
#     def __init__(self):
#         self.seen_ids = set()
#
#     def process_item(self, item, spider):
#         item_id = item.get("id")
#         if item_id in self.seen_ids:
#             raise DropItem(f"Duplicate item found: {item_id}")
#         self.seen_ids.add(item_id)
#         return item

# Enable in settings.py (lower number runs first):
# ITEM_PIPELINES = {
#     "myproject.pipelines.DeduplicatePipeline": 300,
# }


# =============================================================================
# 7. ESSENTIAL `settings.py` OPTIONS (Polite & Resilient Crawling)
# =============================================================================
# ROBOTSTXT_OBEY = True                     # Respect robots.txt
# CONCURRENT_REQUESTS = 8                   # Max parallel requests (default 16)
# DOWNLOAD_DELAY = 1.0                      # Wait 1s between requests to same domain
# AUTOTHROTTLE_ENABLED = True               # Auto-adjust speed based on server latency
# AUTOTHROTTLE_START_DELAY = 1.0
# AUTOTHROTTLE_MAX_DELAY = 10.0
#
# DEFAULT_REQUEST_HEADERS = {
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#     "Accept-Language": "en",
# }
# USER_AGENT = "Mozilla/5.0 (compatible; MyScraper/1.0)"
#
# RETRY_ENABLED = True
# RETRY_TIMES = 3                           # Retry failed 5xx / timeout requests
# FEED_EXPORT_ENCODING = "utf-8"            # Clean UTF-8 output for JSON/CSV


# =============================================================================
# 8. RUNNING A SPIDER PROGRAMMATICALLY (`CrawlerProcess`)
# =============================================================================
# from scrapy.crawler import CrawlerProcess

# process = CrawlerProcess(settings={
#     "FEEDS": {"items.json": {"format": "json", "overwrite": True}},
#     "LOG_LEVEL": "INFO",
#     "DOWNLOAD_DELAY": 1.0,
#     "ROBOTSTXT_OBEY": True,
# })
# process.crawl(AssetsSpider)
# process.start()                           # Blocks until crawl finishes


# =============================================================================
# 9. CUSTOM REQUESTS (POST, Headers, Cookies, Proxy / Meta)
# =============================================================================
# import json
# import scrapy

# Send a POST request with JSON payload:
# yield scrapy.Request(
#     url="https://example.com/api/search",
#     method="POST",
#     headers={"Content-Type": "application/json"},
#     body=json.dumps({"query": "pump"}),
#     callback=self.parse_api,
#     dont_filter=True,                     # Allow duplicate URL if needed
# )

# Or form POST:
# yield scrapy.FormRequest(
#     url="https://example.com/login",
#     formdata={"username": "user", "password": "secret"},
#     callback=self.after_login,
# )


if __name__ == "__main__":
    print("Scrapy cheat sheet loaded cleanly (syntax OK)!")
