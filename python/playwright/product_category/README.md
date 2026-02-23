# Kroger Product Category Scraper - Playwright (Python)

This automated tool is designed to extract comprehensive category and product listing data from Kroger using the Playwright framework in Python. It efficiently captures category hierarchies, product metadata, and navigation structures while utilizing ScrapeOps residential proxies to navigate anti-bot systems. This scraper is ideal for market analysis, competitive pricing research, and inventory monitoring on the Kroger platform.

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

- **categoryId**: Unique identifier for the category (string)
- **categoryName**: The display name of the department or category (string)
- **categoryUrl**: The full URL of the category page (string)
- **description**: SEO and display description of the category (string)
- **products**: List of product items found on the page (array)
- **subcategories**: Related links and sub-department navigation (array)
- **appliedFilters**: Currently active search or category filters (array)
- **bannerImage**: URL to the category header image (string/null)
- **breadcrumbs**: Navigation path leading to the current page (array)
- **pagination**: Details regarding total pages and current position (object/null)

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install playwright beautifulsoup4
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/playwright/product_category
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
- `https://www.kroger.com/pl/bakery-bread/18009?pzn=relevance`
- General Kroger department and shelf listing pages.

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
| `appliedFilters` | array | Array of currently active filters |
| `bannerImage` | null | URL string for the category banner if present |
| `breadcrumbs` | array | List of parent categories and navigation links |
| `categoryId` | string | The internal Kroger ID for the category |
| `categoryName` | string | Human-readable name of the category |
| `categoryUrl` | string | The canonical URL for the category page |
| `description` | string | Textual description of the department |
| `pagination` | null | Object containing page count and current page index |
| `products` | array | List of product objects containing names, prices, and IDs |
| `subcategories` | array | Array of objects containing sub-category names and URLs |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items currently filtering the product results.
- **bannerImage** (null): Usually null unless a specific promotional banner is detected on the category landing page.
- **breadcrumbs** (array): Contains a list of items representing the hierarchical path to the current page.
- **categoryId** (string): e.g., "18009".
- **categoryName** (string): e.g., "Bakery & Bread in Natural & Organic Department".
- **categoryUrl** (string): The full absolute URL of the page.
- **description** (string): A text summary often used for SEO purposes on the Kroger site.
- **pagination** (null): Provides details on multi-page results (total results, page size).
- **products** (array): Contains a list of individual product items extracted from the grid.
- **subcategories** (array): Contains a list of object items including `name`, `url`, and `productCount`.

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

The scraper uses **Playwright** to launch a headless browser instance, which is essential for Kroger as the site relies heavily on JavaScript to render product grids and category details. 

1. **Navigation**: It opens the target Kroger category URL using `async_playwright`.
2. **Stealth**: It employs `playwright_stealth` to hide the automated nature of the browser, reducing the likelihood of being flagged as a bot.
3. **Extraction**: Once the page is loaded, the script parses the DOM to extract category metadata (ID, Name, Description) and iterates through the product grid to collect item details.
4. **Data Pipeline**: Extracted data is passed through a `DataPipeline` class which checks for duplicates based on `categoryId` and product count before appending the result to a `.jsonl` file.
5. **Proxying**: All traffic is routed through ScrapeOps residential proxies via the `PROXY_CONFIG` settings to ensure high success rates and bypass IP-based rate limiting.

## Error Handling & Troubleshooting

- **Timeout Errors**: Kroger pages can be heavy. If the script fails to load, increase the `timeout` parameter in the `goto` or `wait_for_selector` methods.
- **Empty Product Lists**: This often happens if the page hasn't fully rendered. The scraper uses explicit waits, but if selectors change, you may need to update the CSS/XPath selectors in the code.
- **Proxy Authentication**: Ensure your `API_KEY` is correct; otherwise, the ScrapeOps proxy will return a 403 Forbidden error.
- **Duplicate Detection**: The scraper includes a basic duplicate checker. If you are intentionally re-scraping the same page, you may need to clear the `items_seen` set.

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
- [Selenium - Product Category](./python/selenium/product_category/README.md)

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
- **Example Output**: See `example-data/product_category.json` for sample data structure
- **Scraper Code**: See `scraper/kroger_scraper_product_category_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.