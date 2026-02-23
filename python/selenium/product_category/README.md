# Kroger Product Category Scraper - Selenium (Python)

This powerful Selenium-based Python scraper is designed to extract comprehensive product listing data from Kroger category pages. By leveraging Selenium's browser automation and ScrapeOps residential proxies, it effectively navigates through dynamic product grids, extracting essential details like pricing, product IDs, and availability while bypassing sophisticated anti-bot measures.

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

- **appliedFilters (array)**: List of active filters applied to the category view.
- **bannerImage**: URL of the category header or banner image.
- **breadcrumbs (array)**: Navigation path leading to the current category.
- **categoryId**: Unique identifier for the Kroger category.
- **categoryName**: Human-readable name of the category.
- **categoryUrl**: The direct link to the category page.
- **description**: Textual description of the category (if available).
- **pagination (object)**: Details including current page, total pages, and result counts.
- **products (array)**: List of product objects containing names, prices, brands, and ratings.
- **subcategories (array)**: List of related or nested subcategories.

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install selenium beautifulsoup4
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/selenium/product_category
```

2. Edit the URLs in `scraper/kroger_scraper_product_category_v1.py`:

```python
# In kroger_scraper_product_category_v1.py
url = "https://www.kroger.com/pl/bakery-bread/18009"
```

3. Run the scraper:

```bash
python kroger_scraper_product_category_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Kroger_com_product_category_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_category.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.kroger.com/pl/[category-name]/[category-id]`
- `https://www.kroger.com`
- `http://scrapeops:{API_KEY}@residential-proxy.scrapeops.io:8181`

Example URL: `https://www.kroger.com/pl/bakery-bread/18009`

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
| `appliedFilters` | array | Array of filters currently active on the page |
| `bannerImage` | null | URL string for the category banner (null if missing) |
| `breadcrumbs` | array | Array of strings representing the site hierarchy |
| `categoryId` | string | Unique Kroger internal ID for the category |
| `categoryName` | string | The slug or name of the category |
| `categoryUrl` | string | The full URL of the scraped category |
| `description` | null | Short text description of the category |
| `pagination` | object | Object containing nested fields like totalPages and currentPage |
| `products` | array | Array of objects containing individual product details |
| `subcategories` | array | Array of links or names for related sub-sections |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items
- **bannerImage** (null): The visual asset associated with the category header
- **breadcrumbs** (array): Contains a list of items
- **categoryId** (string): 18009
- **categoryName** (string): bakery-bread
- **categoryUrl** (string): https://www.kroger.com/pl/bakery-bread/18009
- **description** (null): Textual summary of the category products
- **pagination** (object): Contains nested data regarding result counts and page links
- **products** (array): Contains a list of object items including brand, price, and productId
- **subcategories** (array): Contains a list of items

### Field Details
The `products` array contains objects with detailed schemas including `aggregateRating` (bestRating, ratingValue, reviewCount), `seller` information (name, url), and pricing data (`price`, `currency`, `preDiscountPrice`).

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

The scraper uses **Selenium** with `undetected_chromedriver` to simulate a real user session on Kroger.com. 

1. **Initialization**: It sets up a WebDriver instance using `selenium-wire` to route traffic through ScrapeOps Residential Proxies.
2. **Navigation**: The scraper visits the specified Category URL and waits for the product grid to render using `WebDriverWait`.
3. **Data Extraction**: It utilizes BeautifulSoup to parse the page source once the JavaScript has finished loading. It extracts category metadata (breadcrumbs, name) and iterates through the product cards.
4. **Processing**: Extracted data is mapped to a `ScrapedData` dataclass, ensuring a consistent structure.
5. **Persistence**: The `DataPipeline` class handles deduplication and writes the results to a `.jsonl` file in real-time to prevent data loss.

## Error Handling & Troubleshooting

- **TimeoutException**: If the page fails to load within the allotted time, the scraper will log a timeout error. Try increasing the wait time or checking your proxy connection.
- **NoSuchElementException**: Kroger frequently updates its DOM structure. If a selector breaks, the scraper logs the missing field and continues to the next item.
- **Rate Limiting**: If you receive 403 or 429 errors, ensure your ScrapeOps API key is active and that you are using residential proxies.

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

This repository provides multiple implementations for scraping Kroger Product Category pages:

### Python Implementations

- [BeautifulSoup - Product Category](./python/BeautifulSoup/product_category/README.md)
- [Playwright - Product Category](./python/playwright/product_category/README.md)

### Node.js Implementations

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
- [Playwright - Product Category](./node/playwright/product_category/README.md)
- [Puppeteer - Product Category](./node/puppeteer/product_category/README.md)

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
- **Example Output**: See `example-data/product_category.json` for sample data structure
- **Scraper Code**: See `scraper/kroger_scraper_product_category_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.