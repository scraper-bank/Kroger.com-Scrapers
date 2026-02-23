# Kroger Product Category Scraper - Cheerio (Node.js)

This specialized Node.js scraper is designed to extract comprehensive category and subcategory data from Kroger. Using the high-performance Cheerio and Axios stack, it efficiently parses HTML to capture product listings, category identifiers, and navigation structures, making it ideal for market research and inventory monitoring.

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

- **Category Metadata**: Category Name (string), Category ID (string), and Description (string)
- **Navigation**: Breadcrumbs (array) and Subcategories (array of objects including name and URL)
- **Visuals**: Banner Image URL (string)
- **Product Listings**: Products (array) and appliedFilters (array)
- **Pagination**: Pagination state and current page details

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install cheerio axios
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/cheerio-axios/product_category
```

2. Edit the URLs in `scraper/kroger_scraper_product_category_v1.js`:

```javascript
// In kroger_scraper_product_category_v1.js
const url = "https://www.kroger.com/pl/bakery-bread/18009";
```

3. Run the scraper:

```bash
node kroger_scraper_product_category_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Kroger_com_product_category_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_category.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.kroger.com/pl/[category-name]/[category-id]`
- `https://www.kroger.com/pl/bakery-bread/18009?pzn=relevance`
- Proxied URLs via ScrapeOps: `https://proxy.scrapeops.io/v1/?...`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps proxy configuration
const proxyUrl = `https://proxy.scrapeops.io/v1/?api_key=${API_KEY}`;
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
| `appliedFilters` | array | Array of currently active filters on the page |
| `bannerImage` | string | URL to the category header or banner image |
| `breadcrumbs` | array | Navigation path leading to the current category |
| `categoryId` | string | Unique numerical identifier for the category |
| `categoryName` | string | The display name of the category |
| `categoryUrl` | string | Full URL of the category page |
| `description` | string | SEO or display description of the category |
| `pagination` | null | Details regarding current page and total pages |
| `products` | array | List of product objects found on the page |
| `subcategories` | array | Array of objects containing nested subcategory links |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items currently filtering the product results.
- **bannerImage** (string): Direct link to the image asset used for the category page.
- **breadcrumbs** (array): Hierarchy list showing the path from Home to the current section.
- **categoryId** (string): The internal ID used by Kroger to identify this specific shelf (e.g., 18009).
- **categoryName** (string): The human-readable title (e.g., Bakery & Bread).
- **categoryUrl** (string): The canonical URL for the category.
- **description** (string): Textual summary often found at the bottom or top of the category page.
- **pagination** (null): Object containing page numbers (if multiple pages exist).
- **products** (array): The main list of product data extracted from the grid.
- **subcategories** (array): Contains a list of object items including names and URLs for deeper navigation.

### Field Details
The `subcategories` array contains objects with `name`, `url`, and `productCount` (if available), allowing for recursive crawling of the store structure.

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

This scraper uses **Axios** to fetch the raw HTML from Kroger and **Cheerio** to parse the DOM. 
1. **Request**: It sends a GET request to the target URL, typically routed through the ScrapeOps Proxy to handle headers and IP rotation.
2. **Parsing**: Cheerio loads the HTML, and the script uses CSS selectors to locate the category title, description, and subcategory links.
3. **Data Pipeline**: The `DataPipeline` class ensures that data is validated and checked for duplicates before being written.
4. **Storage**: Data is streamed to a `.jsonl` file using `fs.appendFile`, which ensures low memory consumption even when processing large categories.

## Error Handling & Troubleshooting

- **403 Forbidden**: This usually indicates anti-bot detection. Ensure your ScrapeOps API key is active and consider using `residential` proxy settings.
- **Empty Product List**: Kroger sometimes renders products via JavaScript. If Cheerio returns empty arrays, check if the data is available in a `__NEXT_DATA__` or similar JSON script tag within the HTML.
- **Timeouts**: Increase the `CONFIG.timeout` value if the server is slow to respond.

### Debugging

Enable detailed logging:

```javascript
// Enable debug logging
console.log('Debug mode enabled');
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
- [Selenium - Product Category](./python/selenium/product_category/README.md)

### Node.js Implementations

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
- **Scraper Code**: See `scraper/kroger_scraper_product_category_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.