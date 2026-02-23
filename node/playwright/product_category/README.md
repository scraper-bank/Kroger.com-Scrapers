# Kroger Product Category Scraper - Playwright (Node.js)

This specialized Node.js scraper is designed to extract comprehensive data from Kroger product category and listing pages. Utilizing the Playwright framework with stealth plugins and Cheerio for high-performance parsing, it efficiently captures category hierarchies, subcategories, and product metadata while navigating Kroger's dynamic web structure.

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

- **appliedFilters (array)**: List of active filters applied to the current view.
- **bannerImage**: URL or data for the category header visual.
- **breadcrumbs (array)**: Navigation path leading to the current category.
- **categoryId**: Unique identifier for the specific Kroger category.
- **categoryName**: The display name of the category (e.g., "Bakery & Bread").
- **categoryUrl**: The canonical URL of the category page.
- **description**: SEO and display text describing the category contents.
- **pagination (object)**: Details including current page, total results, and navigation links.
- **products (array)**: List of product items found within the category.
- **subcategories (array)**: Nested navigation links and related departments.

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install playwright-extra puppeteer-extra-plugin-stealth cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/playwright/product_category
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
- General Kroger department and shelf pages.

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
| `appliedFilters` | array | Array of currently active filters |
| `bannerImage` | null | URL string or null if no banner exists |
| `breadcrumbs` | array | List of parent categories and links |
| `categoryId` | string | The internal numeric ID of the category |
| `categoryName` | string | Human-readable name of the category |
| `categoryUrl` | string | Full URL of the scraped page |
| `description` | string | Textual description of the category |
| `pagination` | object | Object containing nested fields like totalPages and totalResults |
| `products` | array | Array of product objects found on the page |
| `subcategories` | array | Array of objects containing sub-department names and URLs |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items showing which filters are currently narrowing the results.
- **bannerImage** (null): Usually holds the source URL for the promotional image at the top of the page.
- **breadcrumbs** (array): Sequential list of links showing the user's path (e.g., Home > Natural & Organic > Bakery).
- **categoryId** (string): Unique ID used by Kroger's backend (e.g., "18009").
- **categoryName** (string): Example: "Bakery & Bread in Natural & Organic Department".
- **categoryUrl** (string): The direct link to the category being scraped.
- **description** (string): Marketing or SEO text found on the category landing page.
- **pagination** (object): Contains nested data such as `currentPage`, `totalPages`, and `totalResults`.
- **products** (array): A collection of product summaries extracted from the grid.
- **subcategories** (array): List of related navigation links like "Weekly Ad" or "Digital Coupons".

### Field Details
The `subcategories` array contains objects with `name`, `url`, and optionally `productCount`. The `pagination` object is structured to help handle multi-page scraping loops by identifying `nextPageUrl`.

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

The scraper uses **Playwright** with a **Stealth Plugin** to launch a headless browser instance, mimicking real user behavior to bypass basic bot detection. It navigates to the specified Kroger category URL and waits for the dynamic content to load. Once the page is ready, it passes the HTML content to **Cheerio**, a fast jQuery-like library, to parse structured data from the DOM. 

The logic includes a `DataPipeline` class that manages deduplication and saves results incrementally to a `.jsonl` file. The extraction function identifies specific CSS selectors for category titles, breadcrumbs, and product lists. It also handles URL normalization, ensuring all relative links are converted to absolute URLs.

## Error Handling & Troubleshooting

- **Timeout Errors**: Kroger pages can be heavy. Increase the `CONFIG.timeout` value if pages fail to load.
- **Selectors Breaking**: Retail sites frequently update their frontend. If fields return `null`, inspect the page and update the selectors in the `extractData` function.
- **IP Blocks**: If you receive 403 or 401 errors, ensure your ScrapeOps API key is valid and that you are using the residential proxy configuration.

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

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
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