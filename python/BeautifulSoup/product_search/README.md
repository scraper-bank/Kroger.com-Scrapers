# Kroger Product Search Scraper - BeautifulSoup (Python)

This powerful Python scraper allows you to extract comprehensive product search results from Kroger. Using BeautifulSoup and the ScrapeOps Proxy SDK, it efficiently captures product details, search metadata, and category information while navigating Kroger's anti-bot protections.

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

- **Product Information**: Name (string), Brand (string), Product ID (string), and Price (number).
- **Search Metadata**: Search query, total results found, results displayed, and the original search URL.
- **Navigation Data**: Breadcrumbs and pagination details (when available).
- **Discovery Features**: Related searches, product recommendations, and sponsored product listings.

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
cd python/beautifulsoup/product_search
```

2. Edit the URLs in `scraper/kroger_scraper_product_search_v1.py`:

```python
# In kroger_scraper_product_search_v1.py
url = "https://www.kroger.com/search?query=birthday%20cakes&searchType=default_search"
```

3. Run the scraper:

```bash
python kroger_scraper_product_search_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Kroger_com_product_search_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_search.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.kroger.com/search?query={keyword}`
- `https://www.kroger.com/search?query=birthday%20cakes&searchType=default_search`
- General Kroger search result pages containing product grids.

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters, including concurrency limits and output file naming conventions.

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
| `breadcrumbs` | null | List of navigational links (currently null in sample) |
| `pagination` | null | Details about page numbers and next/prev links |
| `products` | array | Array of objects containing individual product details |
| `recommendations` | null | Suggested items based on the search |
| `relatedSearches` | null | List of similar search terms |
| `searchMetadata` | object | Object containing nested fields like query and total results |
| `sponsoredProducts` | null | List of paid/advertised products |

### Field Descriptions

- **breadcrumbs** (null): Navigational path leading to the current search result.
- **pagination** (null): Information regarding the current page and total pages available.
- **products** (array): Contains a list of object items including brand, name, price, and ID.
- **recommendations** (null): Items Kroger suggests based on the user's query.
- **relatedSearches** (null): Alternative search terms suggested by the site.
- **searchMetadata** (object): Contains nested data such as the search query string and result counts.
- **sponsoredProducts** (null): Products that are promoted in the search results.

### Field Details
The `products` array contains objects with the following structure:
- `brand`: The manufacturer or brand name.
- `name`: The full title of the product.
- `price`: Numeric value of the product price.
- `productId`: Unique identifier for the item.
- `url`: Direct link to the product detail page.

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

This scraper uses **Python** and **BeautifulSoup** for lightweight, high-performance HTML parsing. 
1. **Request Generation**: It constructs search URLs based on your queries and routes them through the ScrapeOps Proxy API.
2. **Extraction**: Using BeautifulSoup, it targets specific HTML elements to pull product data and metadata.
3. **Data Pipeline**: Extracted items are passed through a `DataPipeline` class which handles duplicate detection and saves data incrementally to a JSONL file.
4. **Resilience**: It includes a `ThreadPoolExecutor` for concurrent scraping and uses custom utility functions like `detect_currency` and `make_absolute_url` to clean and standardize data.

## Error Handling & Troubleshooting

- **Connection Issues**: If requests fail, ensure your ScrapeOps API key is valid and you have remaining credits.
- **Empty Results**: Kroger often changes its CSS classes. If `products` is empty, inspect the page to see if selectors need updating.
- **Rate Limiting**: If you receive 429 errors, increase the retry delay or reduce concurrency in the script.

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

This repository provides multiple implementations for scraping Kroger Product Search pages:

### Python Implementations

- [Playwright - Product Search](./python/playwright/product_search/README.md)
- [Selenium - Product Search](./python/selenium/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
- [Playwright - Product Search](./node/playwright/product_search/README.md)
- [Puppeteer - Product Search](./node/puppeteer/product_search/README.md)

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
- **Example Output**: See `example-data/product_search.json` for sample data structure
- **Scraper Code**: See `scraper/kroger_scraper_product_search_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.