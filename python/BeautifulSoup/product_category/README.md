# Kroger Product Category Scraper - BeautifulSoup (Python)

This powerful Python scraper is designed to efficiently extract structured data from Kroger product category pages using BeautifulSoup. It leverages the ScrapeOps proxy gateway to bypass anti-bot protections, allowing you to collect comprehensive category information, subcategory links, and product listings from Kroger with high reliability.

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

- **appliedFilters (array)**: List of currently active filters on the category page
- **bannerImage**: URL to the category header image if available
- **breadcrumbs (array)**: Navigation path leading to the current category
- **categoryId**: Unique internal identifier for the Kroger category
- **categoryName**: The human-readable name of the category
- **categoryUrl**: The full URL of the scraped category page
- **description**: SEO or promotional text describing the category
- **pagination**: Details regarding the current page and total pages
- **products (array)**: List of product items found on the page
- **subcategories (array)**: Nested navigation links and related department categories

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
cd python/beautifulsoup/product_category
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
- `https://www.kroger.com/f/[featured-collection-name]`
- `https://www.kroger.com/pl/bakery-bread/18009?pzn=relevance`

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
| `appliedFilters` | array | Array of active filters |
| `bannerImage` | null | URL string or null if no banner exists |
| `breadcrumbs` | array | Array of objects containing link and label |
| `categoryId` | string | Unique Kroger category ID |
| `categoryName` | string | Name of the department or category |
| `categoryUrl` | string | The source URL |
| `description` | string | Category description text |
| `pagination` | null | Pagination object containing page counts |
| `products` | array | Array of product objects |
| `subcategories` | array | Array of objects containing sub-link data |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items currently filtering the results
- **bannerImage** (null): The hero image URL found at the top of the page
- **breadcrumbs** (array): List of parent categories for navigation context
- **categoryId** (string): e.g., "18009"
- **categoryName** (string): e.g., "Bakery & Bread in Natural & Organic Department"
- **categoryUrl** (string): The canonical URL for the category
- **description** (string): Marketing text describing the products in this section
- **pagination** (null): Information about current page and total results
- **products** (array): List of items extracted from the grid
- **subcategories** (array): List of related categories or "Shop by" links

### Field Details
- **subcategories**: Each object in this array typically contains `name`, `url`, and optionally `productCount`.
- **products**: If populated, contains nested dictionaries with price, SKU, and title.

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

This scraper uses **Python** with the **BeautifulSoup** library to parse the HTML structure of Kroger's category pages. 

1. **Request Phase**: It sends HTTP GET requests to Kroger URLs via the ScrapeOps Proxy API. This ensures that requests appear to come from different residential or data center IPs, reducing the risk of blocks.
2. **Extraction Phase**: The scraper uses BeautifulSoup to locate specific HTML tags and classes that contain category metadata, subcategory links, and product information.
3. **Data Pipeline**: Extracted data is validated using a `dataclass` and passed through a `DataPipeline` that checks for duplicates before writing the result to a `.jsonl` file.
4. **Concurrency**: It utilizes `ThreadPoolExecutor` to process multiple category URLs in parallel, significantly increasing throughput for large-scale scraping tasks.

## Error Handling & Troubleshooting

- **403 Forbidden**: This usually means the proxy is being detected or the API key is invalid. Ensure your ScrapeOps API key is correct.
- **Empty Products List**: Kroger often serves data via JSON embedded in `<script>` tags. If selectors break, the script may need updating to target the new HTML structure.
- **Connection Timeouts**: Use the built-in retry logic or increase the timeout parameter in the `requests` call.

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

- [Playwright - Product Category](./python/playwright/product_category/README.md)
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