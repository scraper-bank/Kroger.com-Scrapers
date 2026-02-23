import requests
from bs4 import BeautifulSoup, Tag
from urllib.parse import urlencode, urljoin
import json
import re
from concurrent.futures import ThreadPoolExecutor
import logging
from dataclasses import dataclass, asdict, field
from typing import Dict, Any, Optional, List, Union

API_KEY = "YOUR-API_KEY"

def generate_output_filename() -> str:
    """Generate output filename with current timestamp."""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"kroger_com_product_page_scraper_data_{timestamp}.jsonl"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ScrapedData:
    name: Optional[str] = None
    productId: Optional[str] = None
    brand: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    preDiscountPrice: Optional[float] = None
    currency: Optional[str] = None
    availability: Optional[str] = None
    category: Optional[str] = None
    url: Optional[str] = None
    aggregateRating: Optional[Dict[str, Any]] = None
    images: List[Dict[str, str]] = field(default_factory=list)
    seller: Dict[str, Any] = field(default_factory=dict)
    serialNumbers: List[Dict[str, str]] = field(default_factory=list)
    features: List[str] = field(default_factory=list)
    specifications: List[Any] = field(default_factory=list)
    reviews: List[Any] = field(default_factory=list)
    videos: List[Any] = field(default_factory=list)

class DataPipeline:
    def __init__(self, jsonl_filename="output.jsonl"):
        self.items_seen = set()
        self.jsonl_filename = jsonl_filename

    def is_duplicate(self, input_data: ScrapedData):
        item_key = input_data.productId or input_data.url or str(asdict(input_data))
        if item_key in self.items_seen:
            logger.warning(f"Duplicate item found: {item_key}. Skipping.")
            return True
        self.items_seen.add(item_key)
        return False

    def add_data(self, scraped_data: ScrapedData):
        if not self.is_duplicate(scraped_data):
            with open(self.jsonl_filename, mode="a", encoding="UTF-8") as output_file:
                json_line = json.dumps(asdict(scraped_data), ensure_ascii=False)
                output_file.write(json_line + "\n")
            logger.info(f"Saved item to {self.jsonl_filename}")

def strip_html(text: str) -> str:
    if not text:
        return ""
    clean = re.compile("<[^>]*>")
    return re.sub(clean, " ", text).strip()

def make_absolute_url(url_str: str) -> str:
    if not url_str:
        return ""
    if url_str.startswith(("http://", "https://")):
        return url_str
    if url_str.startswith("//"):
        return "https:" + url_str
    domain = "https://www.kroger.com"
    return urljoin(domain, url_str)

def extract_data(soup: BeautifulSoup) -> Optional[ScrapedData]:
    """Extract structured data from HTML using BeautifulSoup, replicating Go logic."""
    
    # helper for JSON-LD
    json_ld_data = None
    scripts = soup.find_all("script", type="application/ld+json")
    for script in scripts:
        try:
            data = json.loads(script.get_text())
            if isinstance(data, dict) and data.get("@type") == "Product":
                json_ld_data = data
                break
        except Exception:
            continue

    # 1. Rating Extraction Logic
    final_rating_value = 0.0
    final_review_count = 0
    has_rating = False

    rating_stars = (soup.select_one(".ProductDetails-rating") or 
                    soup.select_one("[data-testid='product-ratings-stars']") or 
                    soup.select_one(".kds-Rating-stars"))
    
    review_count_el = (soup.select_one(".ProductDetails-reviews") or 
                       soup.select_one("[data-testid='product-ratings-count']") or 
                       soup.select_one(".kds-Rating-count"))

    rating_text = ""
    if rating_stars:
        rating_text = rating_stars.get("aria-label", "") or rating_stars.get_text()

    count_text = review_count_el.get_text().strip() if review_count_el else ""

    if rating_text and count_text:
        re_rating = re.search(r"([0-9.]+)\s*out of\s*5", rating_text)
        re_count = re.search(r"(\d+)", count_text)

        if re_rating and re_count:
            try:
                f = float(re_rating.group(1))
                i = int(re_count.group(1))
                if f > 0 and i > 0:
                    final_rating_value = f
                    final_review_count = i
                    has_rating = True
            except ValueError:
                pass

    # JSON-LD Fallback for Rating
    if not has_rating and json_ld_data and (rating_stars or review_count_el):
        ar = json_ld_data.get("aggregateRating")
        if isinstance(ar, dict):
            rv = str(ar.get("ratingValue", ""))
            rc = str(ar.get("reviewCount", ""))
            if rv and rc:
                try:
                    f = float(strip_html(rv))
                    i = int(strip_html(rc))
                    if f > 0 and i > 0:
                        final_rating_value = f
                        final_review_count = i
                        has_rating = True
                except ValueError:
                    pass

    aggregate_rating = None
    if has_rating:
        aggregate_rating = {
            "@type": "AggregateRating",
            "ratingValue": final_rating_value,
            "reviewCount": final_review_count,
            "bestRating": 5,
            "worstRating": 1,
        }

    # 2. Availability
    avail_raw = (soup.select_one(".ProductDetails-availability") or 
                 soup.select_one("[data-testid='product-details-availability']"))
    avail_text = avail_raw.get_text().lower() if avail_raw else ""
    availability = "in_stock"
    if "out of stock" in avail_text:
        availability = "out_of_stock"
    elif "in stock" in avail_text:
        availability = "in_stock"

    # 3. Brand
    brand = ""
    if json_ld_data:
        b_data = json_ld_data.get("brand")
        if isinstance(b_data, dict):
            brand = b_data.get("name", "")
        elif isinstance(b_data, str):
            brand = b_data
    if not brand:
        brand_meta = soup.find("meta", property="og:site_name")
        brand = brand_meta.get("content", "") if brand_meta else ""

    # 4. Category
    category = ""
    bc_item = soup.select_one(".Breadcrumbs .breadcrumb-item")
    if bc_item:
        category = bc_item.get_text().strip().lower()

    # 5. Currency logic
    currency = ""
    canonical_url = (soup.find("link", rel="canonical").get("href", "").lower() 
                    if soup.find("link", rel="canonical") else "")
    og_url = (soup.find("meta", property="og:url").get("content", "").lower() 
             if soup.find("meta", property="og:url") else "")
    html_lang = soup.find("html").get("lang", "").lower() if soup.find("html") else ""

    if "kroger.com" in canonical_url or "kroger.com" in og_url or html_lang == "en-us":
        currency = "USD"

    if not currency and json_ld_data:
        offers = json_ld_data.get("offers")
        if isinstance(offers, dict):
            currency = offers.get("priceCurrency", "").upper()
        elif isinstance(offers, list) and len(offers) > 0:
            currency = offers[0].get("priceCurrency", "").upper()

    if not currency:
        curr_meta = (soup.find("meta", property="og:price:currency") or 
                     soup.find("meta", name="twitter:data2"))
        if curr_meta:
            currency = curr_meta.get("content", "")

    if not currency or len(currency) > 3:
        price_area = soup.select_one(".ProductDetails-right-column, .Price, [class*='price'], .ProductDetails-container")
        price_text = price_area.get_text() if price_area else ""
        if re.search(r"\$\s?\d|\bUSD\b", price_text):
            currency = "USD"
        else:
            currency = "USD" # Default fallback per Go code

    # 6. Description
    desc_meta = (soup.find("meta", name="description") or 
                 soup.find("meta", property="og:description"))
    description = desc_meta.get("content", "") if desc_meta else ""

    # 7. Images strategy
    images = []
    seen_urls = set()
    
    # Get product name for alt text
    name_h1 = soup.select_one("h1[data-testid='product-details-name']")
    product_name_for_img = name_h1.get_text().split(",")[0].strip() if name_h1 else ""
    if not product_name_for_img:
        og_t = soup.find("meta", property="og:title")
        if og_t:
            product_name_for_img = og_t.get("content", "").replace("Kroger - ", "").split(",")[0]

    scripts = soup.find_all("script")
    for s in scripts:
        content = s.get_text()
        if "window.__INITIAL_STATE__" not in content:
            continue
        
        raw_data = None
        try:
            if "JSON.parse('" in content:
                start = content.find("JSON.parse('") + 12
                end = content.rfind("')")
                if start > 11 and end > start:
                    inner = content[start:end]
                    # Python's json.loads handles escaped quotes differently than Go's unmarshal string wrapper
                    # but effectively we want the decoded string.
                    json_str = inner.encode('utf-8').decode('unicode_escape')
                    raw_data = json.loads(json_str)
            else:
                parts = content.split("window.__INITIAL_STATE__ =", 1)
                if len(parts) > 1:
                    json_str = parts[1].split(";", 1)[0].strip()
                    raw_data = json.loads(json_str)
            
            if raw_data:
                def find_images_recursive(node):
                    if isinstance(node, dict):
                        if "images" in node and isinstance(node["images"], list):
                            for img_item in node["images"]:
                                if isinstance(img_item, dict):
                                    url = img_item.get("url")
                                    size = img_item.get("size")
                                    perspective = img_item.get("perspective")
                                    if url and size == "xlarge" and url not in seen_urls:
                                        alt = product_name_for_img
                                        if perspective:
                                            alt += f" Perspective: {perspective}"
                                        images.append({"url": make_absolute_url(url), "alt_text": alt})
                                        seen_urls.add(url)
                        for key in node:
                            find_images_recursive(node[key])
                    elif isinstance(node, list):
                        for item in node:
                            find_images_recursive(item)
                
                find_images_recursive(raw_data)
        except Exception:
            continue

    # DOM Fallback Images
    if not images:
        for slide in soup.select(".image-Swiper .swiper-slide[data-testid='main-image-perspective']"):
            zoom_img = slide.select_one("img.iiz__zoom-img")
            main_img = slide.select_one("img.iiz__img")
            img_url = (zoom_img.get("src") if zoom_img else None) or (main_img.get("src") if main_img else None)
            
            if img_url and img_url not in seen_urls:
                aria_label = slide.get("aria-label", "")
                alt = ""
                if "Perspective:" in aria_label:
                    perspective = aria_label.split("Perspective:")[1].strip()
                    alt = f"{product_name_for_img} Perspective: {perspective}"
                else:
                    alt = main_img.get("alt", product_name_for_img) if main_img else product_name_for_img
                
                images.append({"url": make_absolute_url(img_url), "alt_text": alt.strip()})
                seen_urls.add(img_url)

    # 8. Name
    header = soup.select_one("h1[data-testid='product-details-name'], h1.ProductDetails-header")
    product_name = ""
    if header:
        product_name = header.get_text().strip()
        sell_by_el = soup.select_one(".ProductDetails-sellBy, [class*='sellBy']")
        if sell_by_el:
            sell_by = sell_by_el.get_text().strip()
            clean_name = re.sub(r'[^a-z0-9]', '', product_name.lower())
            clean_sell_by = re.sub(r'[^a-z0-9]', '', sell_by.lower())
            if clean_sell_by and clean_sell_by not in clean_name:
                product_name = f"{product_name}, {sell_by}"

    title_tag = soup.find("title").get_text().strip() if soup.find("title") else ""
    if title_tag:
        title_val = title_tag.split(" - Kroger")[0]
        if not product_name or (len(title_val) > len(product_name) and "," in title_val):
            product_name = title_val

    og_title = soup.find("meta", property="og:title")
    if og_title:
        og_val = og_title.get("content", "").replace("Kroger - ", "")
        if not product_name or (len(og_val) > len(product_name) and "," in og_val):
            product_name = og_val

    if (not product_name or "," not in product_name) and json_ld_data:
        n_ld = json_ld_data.get("name")
        if n_ld and len(n_ld) > len(product_name):
            product_name = n_ld

    product_name = re.sub(r'\s+', ' ', product_name).strip()

    # 9. Product ID & Serial Numbers
    product_id = ""
    def extract_digits(raw: str) -> str:
        cleaned = re.sub(r'\D+', '', raw)
        return cleaned if 10 <= len(cleaned) <= 16 else ""

    url_src = (soup.find("link", rel="canonical").get("href", "") if soup.find("link", rel="canonical") else "") or \
              (soup.find("meta", property="og:url").get("content", "") if soup.find("meta", property="og:url") else "")
    
    if url_src:
        matches = re.findall(r'\d{10,14}', url_src)
        if matches:
            product_id = matches[-1]

    if not product_id:
        sku_text = soup.select_one("[data-testid='product-details-id'], .ProductDetails-productId, .ProductDetails-header-sku")
        if sku_text:
            product_id = extract_digits(sku_text.get_text())

    if not product_id and json_ld_data:
        gtin = json_ld_data.get("gtin13") or json_ld_data.get("sku") or json_ld_data.get("gtin")
        if isinstance(gtin, str):
            product_id = extract_digits(gtin)

    if not product_id:
        img_meta = soup.find("meta", property="og:image")
        img_src = img_meta.get("content", "") if img_meta else ""
        if img_src:
            matches = re.findall(r'\d{10,14}', img_src)
            if matches:
                product_id = matches[-1]

    product_id = extract_digits(product_id)
    
    serial_numbers = []
    if product_id:
        serial_numbers.append({"type": "Other", "value": product_id})

    # 10. Final Assembly
    return ScrapedData(
        name=product_name,
        productId=product_id,
        brand=brand,
        description=description,
        currency=currency,
        availability=availability,
        category=category,
        url=make_absolute_url(url_src),
        aggregateRating=aggregate_rating,
        images=images,
        seller={
            "name": brand,
            "rating": None,
            "url": "https://www.kroger.com",
        },
        serialNumbers=serial_numbers
    )

def scrape_page(url: str, pipeline: DataPipeline, retries: int = 3) -> None:
    """Scrape a single page with retry logic."""
    payload = {
        "api_key": API_KEY,
        "url": url,
        "optimize_request": True,
    }

    tries = 0
    success = False

    while tries <= retries and not success:
        try:
            proxy_url = 'https://proxy.scrapeops.io/v1/?' + urlencode(payload)
            response = requests.get(proxy_url, timeout=30)

            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "lxml") # Using lxml as suggested for performance
                scraped_data = extract_data(soup)
                
                if scraped_data:
                    # Sync URL in data if needed
                    if not scraped_data.url:
                        scraped_data.url = url
                    pipeline.add_data(scraped_data)
                    success = True
                else:
                    logger.warning(f"No data extracted from {url}")
            else:
                logger.warning(f"Request failed for {url} with status {response.status_code}")
        except Exception as e:
            logger.error(f"Exception scraping {url}: {e}")
        finally:
            tries += 1

    if not success:
        logger.error(f"Failed to scrape {url} after {retries} retries.")

def concurrent_scraping(urls: List[str], max_threads: int = 1, max_retries: int = 3, output_file: str = None) -> None:
    """Scrape multiple URLs concurrently."""
    if output_file is None:
        output_file = generate_output_filename()
    pipeline = DataPipeline(jsonl_filename=output_file)
    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        futures = [executor.submit(scrape_page, url, pipeline, max_retries) for url in urls]
        for future in futures:
            future.result()

if __name__ == "__main__":
    urls = [
        "https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027?fulfillment=PICKUP",
    ]

    logger.info("Starting concurrent scraping...")
    concurrent_scraping(urls, max_threads=1, max_retries=3)
    logger.info("Scraping complete.")