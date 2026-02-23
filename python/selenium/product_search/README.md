# Kroger Product Search Scraper - Selenium (Python)

This powerful Python-based scraper is designed to extract comprehensive search results from Kroger. Using Selenium and the undetected-chromedriver, it effectively navigates Kroger's search pages to collect product data, related searches, and metadata. It features integrated ScrapeOps residential proxy support to handle anti-bot measures and ensure reliable data collection at scale.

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

- **searchMetadata (object)**: Details about the search execution, including the query string, search type, and the direct search URL.
- **relatedSearches (array)**: A list of suggested search terms and their corresponding URLs (e.g., "Weekly Ad", "Digital Coupons").
- **products (array)**: Individual product listings found on the search result page (Note: returns null if no products are found or if they are loaded dynamically via separate JSON elements).
- **breadcrumbs (array)**: Navigation path for the current search category.
- **pagination (object)**: Information regarding total pages and current page position.
- **sponsoredProducts (array)**: List of products marked as advertisements within the search results.
- **recommendations (array)**: Personalized or trending product suggestions related to the search.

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
cd python/selenium/product_search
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

- `https://www.kroger.com/search?query=[KEYWORD]`
- `https://www.kroger.com/search?query=[KEYWORD]&searchType=default_search`
- General Kroger search result pages containing product listings.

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
| `breadcrumbs` | null | null value |
| `pagination` | null | null value |
| `products` | null | null value |
| `recommendations` | null | null value |
| `relatedSearches` | array | Array of objects containing searchTerm and url |
| `searchMetadata` | object | Object containing query, resultsDisplayed, searchType, searchUrl, and totalResults |
| `sponsoredProducts` | null | null value |

### Field Descriptions

- **breadcrumbs** (null): Navigation hierarchy for the current page.
- **pagination** (null): Details about the result pages available.
- **products** (null): The main list of product results (populated when items are found).
- **recommendations** (null): Suggested items based on the search query.
- **relatedSearches** (array): Contains a list of object items including the search term and its destination link.
- **searchMetadata** (object): Contains nested data regarding the search query and result counts.
- **sponsoredProducts** (null): Products that are paid advertisements.

### Field Details
- **relatedSearches**: Each item in the array contains `searchTerm` (string) and `url` (string).
- **searchMetadata**: Includes `query` (the searched term), `searchType` (e.g., "keyword"), and `searchUrl` (the full URL used for the request).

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

This scraper uses **Selenium** with the `undetected_chromedriver` library to mimic a real user session, which is essential for bypassing basic automated-browser detection. 

1. **Initialization**: It sets up a thread-local WebDriver instance to allow for concurrent scraping.
2. **Proxy Integration**: It routes traffic through ScrapeOps Residential Proxies using `selenium-wire` to mask the scraper's origin.
3. **Navigation**: The scraper loads the specified Kroger search URL and uses `WebDriverWait` to ensure elements are present before extraction.
4. **Extraction**: It parses the page source (often looking for nested JSON data or specific HTML classes) to populate the `ScrapedData` dataclass.
5. **Data Pipeline**: Extracted items are passed through a pipeline that checks for duplicates before appending them to a `.jsonl` file.

## Error Handling & Troubleshooting

- **Timeout Errors**: If the page fails to load, ensure your internet connection is stable and the ScrapeOps API key is valid.
- **Stale Elements**: The scraper uses `StaleElementReferenceException` handling to retry extraction if the DOM updates mid-process.
- **Rate Limiting**: If you receive 403 or 429 errors, increase the delay between requests or check your ScrapeOps dashboard for usage limits.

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

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)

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