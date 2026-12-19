"""
Beautiful Soup 4 (`bs4` — HTML/XML Parsing & Web Scraping) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Version Check, Fetching & Parsing HTML (Parsers:
html.parser, lxml, html5lib), Finding Elements (`find`, `find_all`), CSS Selectors
(`select`, `select_one`), Navigating the DOM Tree (Parents, Children, Siblings),
Extracting Text & Attributes, Scraping HTML Tables to Pandas, Modifying & Cleaning
the DOM (`decompose`, `extract`, `replace_with`), and Polite Scraping Best Practices
(Headers, Timeouts, Rate Limiting, Error Handling).

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks that require `bs4`, `requests`, `lxml`, or network access are
commented out so the file passes syntax checks cleanly and stays safe to keep
alongside your projects.
"""

# =============================================================================
# 1. INSTALLATION & VERSION CHECK
# =============================================================================
# Install: pip install -U beautifulsoup4 requests lxml
# import bs4
# from bs4 import BeautifulSoup
# print("Beautiful Soup version:", bs4.__version__)


# =============================================================================
# 2. PARSING HTML (From String, Local File, or HTTP Response)
# =============================================================================
# from bs4 import BeautifulSoup

# sample_html = """
# <html>
#   <body>
#     <div class="card" data-id="101">
#       <h2 class="title">Pump P-101</h2>
#       <span class="temp">72.4 C</span>
#       <a href="/assets/p101" class="link">Details</a>
#     </div>
#   </body>
# </html>
# """

# Parsers:
# - "html.parser" : Built into Python (zero extra deps, good default)
# - "lxml"        : Fastest & very lenient (requires `pip install lxml`)
# - "html5lib"    : Most browser-accurate, slowest (requires `pip install html5lib`)
# - "xml"         : For XML / RSS feeds (requires `lxml`)
# soup = BeautifulSoup(sample_html, "html.parser")

# Load from a local HTML file
# with open("page.html", "r", encoding="utf-8") as f:
#     soup_file = BeautifulSoup(f, "html.parser")

# Pretty-print HTML for debugging
# print(soup.prettify())


# =============================================================================
# 3. FINDING ELEMENTS (`find` & `find_all`)
# =============================================================================
# from bs4 import BeautifulSoup

# Single first match (returns Tag or None)
# first_div = soup.find("div", class_="card")          # Note trailing underscore: class_
# by_id = soup.find(id="main-content")
# by_attr = soup.find("div", attrs={"data-id": "101"})

# Multiple matches (returns ResultSet / list of Tags)
# all_links = soup.find_all("a", href=True)            # Only <a> tags that have an href
# all_headers = soup.find_all(["h1", "h2", "h3"])      # Match multiple tag names
# first_5 = soup.find_all("p", limit=5)                # Cap number of results

# Match by text content (exact string or regex)
# import re
# matches = soup.find_all("span", string=re.compile(r"\d+\.\d+\s*C"))


# =============================================================================
# 4. CSS SELECTORS (`select` & `select_one` — Often Cleaner Than `find_all`)
# =============================================================================
# from bs4 import BeautifulSoup

# Single first match
# title_el = soup.select_one("div.card h2.title")      # Descendant selector
# exact_link = soup.select_one("a[href^='/assets/']")  # Attribute starts-with (^=)

# All matches
# cards = soup.select("div.card")                      # By class
# temps = soup.select(".card > span.temp")             # Direct child (>)
# links_with_asset = soup.select("a[href*='p101']")    # Attribute contains (*=)
# data_ids = soup.select("[data-id]")                  # Any tag having attribute data-id


# =============================================================================
# 5. EXTRACTING TEXT, ATTRIBUTES & STRUCTURED RECORDS
# =============================================================================
# from bs4 import BeautifulSoup

# card = soup.select_one("div.card")
# if card:
#     # Clean text extraction (strip whitespace, join nested tags with separator)
#     title = card.select_one("h2.title").get_text(strip=True)
#     full_text = card.get_text(separator=" | ", strip=True)
#
#     # Attributes (use .get() to avoid KeyError if missing)
#     asset_id = card.get("data-id")
#     href = card.select_one("a").get("href", "")
#     classes = card.get("class")                      # Returns list, e.g. ['card']
#
#     record = {"id": asset_id, "title": title, "href": href, "text": full_text}
#     print(record)


# =============================================================================
# 6. NAVIGATING THE DOM TREE (Parents, Children & Siblings)
# =============================================================================
# from bs4 import BeautifulSoup

# tag = soup.select_one("h2.title")

# Upward navigation
# parent = tag.parent                                  # Immediate parent Tag
# ancestor = tag.find_parent("div", class_="card")     # First matching ancestor

# Downward navigation
# direct_children = [c for c in parent.children if getattr(c, "name", None)]

# Sideways navigation (siblings — skip whitespace NavigableStrings with find_*)
# next_el = tag.find_next_sibling("span")
# prev_el = next_el.find_previous_sibling("h2")


# =============================================================================
# 7. SCRAPING HTML TABLES (Pure BS4 & Quick Pandas Shortcut)
# =============================================================================
# from bs4 import BeautifulSoup

# --- A. Manual BS4 extraction ---
# table = soup.find("table")
# if table:
#     headers = [th.get_text(strip=True) for th in table.select("thead th")]
#     rows = []
#     for tr in table.select("tbody tr"):
#         cells = [td.get_text(strip=True) for td in tr.find_all("td")]
#         if cells:
#             rows.append(dict(zip(headers, cells)) if headers else cells)

# --- B. Pandas shortcut for clean tables ---
# import pandas as pd
# dfs = pd.read_html(str(table))                       # Returns a list of DataFrames
# df = dfs[0]


# =============================================================================
# 8. CLEANING & MODIFYING THE DOM (Before Text Extraction)
# =============================================================================
# from bs4 import BeautifulSoup

# Remove noisy tags completely (scripts, styles, ads, navbars)
# for noisy in soup(["script", "style", "noscript", "footer", "nav"]):
#     noisy.decompose()                                # Destroys tag & contents in-place

# Remove a tag and return it for inspection/reuse
# removed_tag = soup.find("span").extract()

# Modify attributes or inner text
# link = soup.find("a")
# if link:
#     link["target"] = "_blank"
#     link.string = "View Asset"


# =============================================================================
# 9. POLITE SCRAPING TEMPLATE (`requests` + `BeautifulSoup`)
# =============================================================================
# import time
# import requests
# from urllib.parse import urljoin
# from bs4 import BeautifulSoup

# def fetch_soup(url: str, timeout: int = 15) -> BeautifulSoup:
#     headers = {
#         "User-Agent": (
#             "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
#         )
#     }
#     with requests.Session() as session:
#         resp = session.get(url, headers=headers, timeout=timeout)
#         resp.raise_for_status()                      # Raise HTTPError on 4xx / 5xx
#         return BeautifulSoup(resp.text, "lxml")

# Example pagination / relative URL resolution
# base_url = "https://example.com/catalog/"
# soup = fetch_soup(base_url)
# for a in soup.select("a.item-link"):
#     full_url = urljoin(base_url, a.get("href", ""))  # Safely resolves relative paths
#     print(a.get_text(strip=True), "->", full_url)
# time.sleep(1.0)                                      # Be polite: throttle requests


if __name__ == "__main__":
    print("Beautiful Soup cheat sheet loaded cleanly (syntax OK)!")
