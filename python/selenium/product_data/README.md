# Kroger Product Data Scraper - Selenium (Python)

This powerful Python-based scraper allows you to extract comprehensive product information from Kroger. Using Selenium and the Undetected Chromedriver, it effectively navigates Kroger's dynamic web pages to capture pricing, availability, and detailed product specifications. It is designed for scalability and includes built-in integration with ScrapeOps for proxy rotation and anti-bot bypass.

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

- **Product Identity**: Name (string), Product ID (string), Brand (string), and Category (string)
- **Pricing & Availability**: Current Price (number/null), Pre-discount Price (number/null), Currency (string), and Availability status (string)
- **Media**: Images (array of objects with URLs and alt text) and Videos (array)
- **Ratings & Reviews**: Aggregate Rating (object with best, worst, and current values) and individual Reviews (array)
- **Product Details**: Full Description (string), Features (array), Specifications (array), and Serial Numbers (array)
- **Seller Info**: Seller name, rating, and store URL (object)

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install selenium beautifulsoup4 undetected-chromedriver selenium-wire
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/selenium/product_data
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
- General Kroger product detail pages.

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
| `aggregateRating` | object | Object containing nested rating values (best, worst, value) |
| `availability` | string | Stock status (e.g., "in_stock") |
| `brand` | string | The brand name of the product |
| `category` | string | Product category/department |
| `currency` | string | Three-letter currency code (USD) |
| `description` | string | Full product description text |
| `features` | array | List of highlighted product features |
| `images` | array | Array of objects containing URLs and alt text |
| `name` | string | Full product title |
| `preDiscountPrice` | null/number | Original price before discounts |
| `price` | null/number | Current selling price |
| `productId` | string | Unique Kroger product identifier |
| `reviews` | array | List of customer reviews |
| `seller` | object | Details about the merchant selling the item |
| `serialNumbers` | array | Unique identifiers or GTINs |
| `specifications` | array | Technical specifications list |
| `url` | string | Canonical product URL |
| `videos` | array | Associated product video links |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including `ratingValue`, `bestRating`, and `worstRating`.
- **availability** (string): Current availability status, typically "in_stock".
- **brand** (string): Manufacturer or brand name.
- **category** (string): The department the product belongs to (e.g., "produce").
- **currency** (string): The currency of the price (USD).
- **description** (string): Detailed text content describing the product.
- **features** (array): Contains a list of highlighted feature strings.
- **images** (array): Contains a list of objects with `url` and `alt_text`.
- **name** (string): The human-readable name of the product.
- **preDiscountPrice** (null): The price before any sales or coupons were applied.
- **price** (null): The current active price of the item.
- **productId** (string): The unique ID used by Kroger (e.g., 0003338320027).
- **reviews** (array): Contains a list of individual review objects.
- **seller** (object): Contains nested data about the seller, defaulting to Kroger.
- **serialNumbers** (array): List of identifiers like UPC or GTIN.
- **specifications** (array): List of technical product specs.
- **url** (string): The direct link to the product page.
- **videos** (array): List of video URLs if available.

### Field Details
- **Images**: Provides various sizes (thumbnail, small, medium, large, xlarge) and perspectives (front, back, left, right).
- **Seller**: Defaults to Kroger with a rating and URL, but can vary for third-party marketplace items.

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

This scraper uses **Selenium** with **undetected-chromedriver** to mimic a real user session. 
1. **Navigation**: It initializes a browser instance and navigates to the provided Kroger product URL.
2. **Extraction**: It waits for JavaScript-heavy elements to load (using `WebDriverWait`) and then extracts data using a combination of Selenium's `find_element` methods and BeautifulSoup for fast HTML parsing.
3. **Data Processing**: Extracted data is mapped to a `ScrapedData` dataclass to ensure consistency.
4. **Concurrency**: It utilizes a `ThreadPoolExecutor` to handle multiple product URLs simultaneously, with thread-local storage managing unique WebDriver instances per thread.
5. **Persistence**: Data is validated for duplicates via the `DataPipeline` and saved into a JSONL file.

## Error Handling & Troubleshooting

- **Timeouts**: If the page fails to load within the specified time, a `TimeoutException` is caught, and the scraper will attempt a retry.
- **Missing Elements**: Uses `NoSuchElementException` handling to ensure the scraper doesn't crash if a specific field (like a discount price) is missing.
- **Duplicate Prevention**: The `DataPipeline` tracks `productId` to ensure the same item isn't saved twice in a single run.
- **Proxy Issues**: If the ScrapeOps proxy returns an error, the scraper logs the event and retries based on the configured logic.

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

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Playwright - Product Data](./python/playwright/product_data/README.md)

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

The scraper supports concurrent requests. See the scraper code for configuration options.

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