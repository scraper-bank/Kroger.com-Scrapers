# Kroger Product Search Scraper - Playwright (Node.js)

This specialized tool automates the extraction of search results from Kroger, one of the largest grocery retailers in the United States. Built with Node.js and Playwright, the scraper efficiently captures product listings, search metadata, and related suggestions while leveraging ScrapeOps for robust anti-bot bypass. It is ideal for competitive price monitoring, inventory tracking, and market analysis within the grocery sector.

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

- **Search Metadata**: Query details, result counts, and search types (object)
- **Product Listings**: Array of items found in search results (currently empty in sample, but structured for extraction)
- **Related Searches**: Suggested keywords and their corresponding URLs (array of objects)
- **Breadcrumbs**: Navigation path for the current search context
- **Pagination**: Information regarding total pages and current position
- **Recommendations**: Personalized or trending product suggestions
- **Sponsored Products**: Promoted items appearing within search results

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
cd node/playwright/product_search
```

2. Edit the URLs in `scraper/kroger_scraper_product_search_v1.js`:

```javascript
// In kroger_scraper_product_search_v1.js
const url = "https://www.kroger.com/search?query=birthday%20cakes&searchType=default_search";
```

3. Run the scraper:

```bash
node kroger_scraper_product_search_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Kroger_com_product_search_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_search.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.kroger.com/search?query=[KEYWORD]`
- `https://www.kroger.com/search?query=[KEYWORD]&searchType=default_search`
- `https://www.kroger.com/` (General home page for initial navigation)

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
| `breadcrumbs` | null | Navigation links for the current page context |
| `pagination` | null | Details about page numbers and total results |
| `products` | array | Array of extracted product objects |
| `recommendations` | null | Suggested items based on the search |
| `relatedSearches` | array | Array of objects containing search terms and URLs |
| `searchMetadata` | object | Object containing nested fields like query and totalResults |
| `sponsoredProducts` | null | List of paid promotional items |

### Field Descriptions

- **breadcrumbs** (null): Navigation breadcrumb path.
- **pagination** (null): Information regarding current page and total available pages.
- **products** (array): Contains a list of product items including names, prices, and IDs.
- **recommendations** (null): Suggested products related to the user's intent.
- **relatedSearches** (array): Contains a list of object items with `searchTerm` and `url` keys.
- **searchMetadata** (object): Contains nested data regarding the search execution (query string, result count).
- **sponsoredProducts** (null): Items that are marked as sponsored or advertised.

### Field Details
The `searchMetadata` object specifically includes `query` (string), `resultsDisplayed` (number), and `searchUrl` (string). The `relatedSearches` array contains objects with `searchTerm` (string) and absolute `url` (string).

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

This scraper uses **Playwright** with the **Stealth Plugin** to launch a headless Chromium browser instance. It navigates to the specified Kroger search URL and waits for the page content to load. Once the page is ready, it passes the raw HTML to **Cheerio** for fast, server-side parsing. The script identifies search result containers, iterates through product cards, and extracts relevant metadata. It also features a `DataPipeline` class that ensures data is saved incrementally to a `.jsonl` file and prevents duplicate items from being recorded in the same run.

## Error Handling & Troubleshooting

- **Timeout Errors**: If the page fails to load, increase the `CONFIG.timeout` value in the script.
- **Empty Results**: Kroger often requires a valid zip code or store selection to show inventory; ensure the session or cookies reflect a valid location if needed.
- **Selector Failures**: If Kroger updates their frontend, the `extractData` function may return null. Use the debug logging below to identify missing elements.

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

This repository provides multiple implementations for scraping Kroger Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)
- [Selenium - Product Search](./python/selenium/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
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
- **Scraper Code**: See `scraper/kroger_scraper_product_search_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.