# Kroger Product Data Scraper - BeautifulSoup (Python)

This specialized Python scraper efficiently extracts comprehensive product information from Kroger.com using the BeautifulSoup library. It is designed to capture high-fidelity retail data including pricing, availability, and detailed product specifications while leveraging ScrapeOps for enhanced request reliability and anti-bot bypass.

## Table of Contents

- [What This Scraper Extracts](#what-this-scraper-extracts)
- [Quick Start](#quick-start)
- [Supported URLs](#supported-urls)
- [Configuration](#configuration)
- [Output Schema](#output-schema)
- [Anti-Bot Protection](#anti-bot-protection)
- [How It Works](#how-it-works)
- [Error Handling & Troubleshooting](#error-handling--troubleshooting)
- [Alternative Implementations](#alternative-implementations)

## What This Scraper Extracts

- **Product Identity**: Name (string), Product ID (string), and Brand (string)
- **Pricing & Availability**: Current Price (number), Pre-discount Price (number), Currency (string), and Stock Status (string)
- **Media**: Product Images (array of objects with URLs and alt text) and Videos (array)
- **Descriptions**: Full product description (string) and Feature bullets (array)
- **Ratings**: Aggregate rating value (number) and Review count (number)
- **Seller Info**: Seller name and store URL (object)
- **Technical Data**: Specifications (array) and Serial Numbers (array)

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install -r requirements.txt
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/beautifulsoup/product_data
```

2. Edit the URLs in `scraper/kroger_scraper_product_data_v1.py`:

```python
# In kroger_scraper_product_data_v1.py
url = "https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027"
```

3. Run the scraper:

```bash
python kroger_scraper_product_data_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Kroger_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.kroger.com/p/[product-name]/[product-id]`
- `https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027?fulfillment=PICKUP`
- URLs containing specific fulfillment parameters like `?fulfillment=SHIP` or `?fulfillment=PICKUP`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```python
# ScrapeOps proxy configuration
proxy_url = f"https://proxy.scrapeops.io/v1/?api_key={API_KEY}"
```

**ScrapeOps Features:**
- Proxy rotation (may help reduce IP blocking)
- Request header optimization (can help reduce detection)
- Rate limiting management
- Note: CAPTCHA challenges may occur depending on site behavior and cannot be guaranteed to be resolved automatically

## Output Schema

The scraper outputs data in JSONL format (one JSON object per line). Each object contains:

| Field | Type | Description |
| :--- | :--- | :--- |
| `aggregateRating` | object | Object containing nested fields (ratingValue, reviewCount, etc.) |
| `availability` | string | Current stock status (e.g., "in_stock") |
| `brand` | string | The manufacturer or brand name |
| `category` | string | Product category breadcrumbs |
| `currency` | string | Currency code (e.g., "USD" or "CAD") |
| `description` | string | Detailed product description text |
| `features` | array | List of key product features/bullets |
| `images` | array | Array of objects containing image URLs and alt text |
| `name` | string | Full title of the product |
| `preDiscountPrice` | null | Original price before discounts (if available) |
| `price` | null | Current selling price |
| `productId` | string | Unique identifier for the product |
| `reviews` | array | List of individual review objects |
| `seller` | object | Information about the merchant (name, rating, URL) |
| `serialNumbers` | array | List of associated GTIN or serial identifiers |
| `specifications` | array | List of technical attributes |
| `url` | string | The direct URL to the product page |
| `videos` | array | List of product video links |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including `ratingValue` (the average score) and `reviewCount`.
- **availability** (string): Indicates if the item is currently purchasable (e.g., "in_stock").
- **brand** (string): The brand name, such as "Kroger" or "Private Selection".
- **category** (string): High-level category classification.
- **currency** (string): The currency used for pricing, typically "USD".
- **description** (string): Cleaned text content describing the product.
- **features** (array): Contains a list of bullet points highlighting specific product benefits.
- **images** (array): Contains a list of object items with `url` and `altText` keys.
- **name** (string): The primary title displayed on the product page.
- **preDiscountPrice** (null): The MSRP or list price before sales; may be null if no discount is active.
- **price** (null): The current checkout price; may be null if price is hidden or unavailable.
- **productId** (string): The unique SKU or ID used by Kroger.
- **reviews** (array): Contains a list of individual user review objects.
- **seller** (object): Contains nested data about the entity fulfilling the order.
- **serialNumbers** (array): Contains a list of GTINs, UPCs, or other identifiers.
- **specifications** (array): Contains a list of technical or nutritional facts.
- **url** (string): The canonical URL of the scraped product page.
- **videos** (array): Contains a list of video assets associated with the product.

### Field Details
- **aggregateRating**: Uses schema.org standards for rating extraction.
- **images**: Captures multiple sizes and angles (Front, Back, Left, Right) when available.
- **seller**: Usually defaults to "Kroger" but can capture third-party marketplace data where applicable.

## Anti-Bot Protection

This scraper can integrate with ScrapeOps to help handle Kroger's anti-bot measures:

### Why ScrapeOps?

Kroger may employ various anti-scraping measures including:
- Rate limiting and IP blocking
- Browser fingerprinting
- CAPTCHA challenges (may occur depending on site behavior)
- JavaScript rendering requirements
- Request pattern analysis

### ScrapeOps Integration

The scraper can use ScrapeOps proxy service which may provide:

1. **Proxy Rotation**: May help distribute requests across multiple IP addresses
2. **Request Optimization**: May optimize headers and request patterns to reduce detection
3. **Retry Logic**: Built-in retry mechanism with exponential backoff

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

### Getting Started with ScrapeOps

1. Sign up for a free account at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
2. Get your API key from the dashboard
3. Replace `YOUR-API-KEY` in the scraper code
4. The scraper can use ScrapeOps for requests (if configured)

**Free Tier**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

## How It Works

The scraper follows a structured pipeline to convert raw HTML into clean data:
1. **Request Phase**: It uses the `requests` library to fetch the page content. To bypass basic detection, it routes requests through the ScrapeOps Proxy API.
2. **Parsing Phase**: It utilizes **BeautifulSoup** to parse the HTML. It specifically looks for `JSON-LD` scripts which often contain structured schema data (Schema.org) for products, ensuring high accuracy.
3. **Data Extraction**: A dedicated `extract_data` function maps HTML elements and JSON-LD fields to a predefined `ScrapedData` dataclass.
4. **Processing**: It includes a `DataPipeline` that checks for duplicate products (based on Product ID or URL) to prevent redundant entries in your dataset.
5. **Storage**: Data is streamed into a `.jsonl` file, ensuring that even if the process is interrupted, previously scraped data is saved safely.

## Error Handling & Troubleshooting

- **Empty Fields**: Kroger often loads pricing via JavaScript. If `price` returns null, consider switching to a Playwright or Selenium implementation.
- **403 Forbidden**: This usually means your IP has been flagged. Ensure your ScrapeOps API key is active and that you are using the proxy URL.
- **Selector Failures**: If the site layout changes, the `extract_data` function may need updates. Check if the `JSON-LD` scripts are still present in the page source.
- **Connection Timeouts**: Use the built-in `ThreadPoolExecutor` with a reasonable number of workers to avoid overwhelming your connection.

### Debugging

Enable detailed logging:

```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

This will show:
- Request URLs and responses
- Extraction steps
- Parsing errors
- Retry attempts

### Retry Logic

The scraper includes retry logic with configurable retry attempts and exponential backoff.

## Alternative Implementations

This repository provides multiple implementations for scraping Kroger Product Data pages:

### Python Implementations

- [Playwright - Product Data](./python/playwright/product_data/README.md)
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
- [Playwright - Product Data](./node/playwright/product_data/README.md)
- [Puppeteer - Product Data](./node/puppeteer/product_data/README.md)

### Choosing the Right Implementation

**Use BeautifulSoup/Cheerio** when:
- You need fast, lightweight scraping
- JavaScript rendering is not required
- You want minimal dependencies
- You're scraping simple HTML pages

**Use Playwright** when:
- You need modern browser automation with excellent API
- You want built-in waiting and auto-waiting features
- You need cross-browser support (Chromium, Firefox, WebKit)
- You want reliable network interception

**Use Puppeteer** when:
- You only need Chromium/Chrome support
- You want a mature, stable API
- You need Chrome DevTools Protocol features
- You prefer a smaller dependency footprint

**Use Selenium** when:
- You need maximum browser compatibility
- You're working with legacy systems
- You need WebDriver standard compliance
- You want the most widely-used framework


## Performance Considerations

### Concurrency

The scraper supports concurrent requests using `ThreadPoolExecutor`. See the scraper code for configuration options.

**Recommendations:**
- Start with minimal concurrency for testing
- Gradually increase based on your ScrapeOps plan limits
- Monitor for rate limiting or blocking

### Output Format

Data is saved in JSONL format (one JSON object per line):
- Efficient for large datasets
- Easy to process line-by-line
- Can be imported into databases or data processing tools
- Each line is a complete, valid JSON object

### Memory Usage

The scraper processes data incrementally:
- Products are written to file immediately after extraction
- No need to load entire dataset into memory
- Suitable for scraping large pages

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
3. **Handle Errors Gracefully**: Implement proper error handling and logging
4. **Validate URLs**: Ensure URLs are valid Kroger pages before scraping
5. **Update Selectors**: Kroger may change HTML structure; update selectors as needed
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Framework Documentation**: See framework-specific documentation
- **Example Output**: See `example-data/product_data.json` for sample data structure
- **Scraper Code**: See `scraper/kroger_scraper_product_data_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.