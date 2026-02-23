# Kroger Product Search Scraper - Puppeteer (Node.js)

This specialized Kroger Product Search scraper is a high-performance Node.js tool designed to extract comprehensive search results from Kroger.com. Utilizing the Puppeteer framework with stealth plugins and ScrapeOps proxy integration, it efficiently captures product lists, search metadata, and related search terms while navigating complex retail web structures.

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

- **Search Metadata**: Query details, total results count, and search type
- **Products**: Detailed array of product items appearing in search results
- **Related Searches**: List of suggested search terms and their corresponding URLs
- **Pagination**: Navigation data for multi-page search results
- **Breadcrumbs**: Category path information
- **Recommendations**: Suggested alternative products
- **Sponsored Products**: Identified advertisement listings within search results

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install puppeteer cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/puppeteer/product_search
```

2. Edit the URLs in `scraper/kroger_scraper_product_search_v1.js`:

```javascript
// In kroger_scraper_product_search_v1.js
const url = "https://www.kroger.com/search?query=birthday%20cakes";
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

- `https://www.kroger.com`
- `https://www.kroger.com/search?query=`
- `https://www.kroger.com/search?query=birthday%20cakes&searchType=default_search`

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
| `breadcrumbs` | null | null value |
| `pagination` | null | null value |
| `products` | array | Array |
| `recommendations` | null | null value |
| `relatedSearches` | array | Array of objects |
| `searchMetadata` | object | Object containing nested fields |
| `sponsoredProducts` | null | null value |

### Field Descriptions

- **breadcrumbs** (null): Navigation links showing the path to the current page.
- **pagination** (null): Information about current page and total pages available.
- **products** (array): Contains a list of items including titles, prices, and images.
- **recommendations** (null): Suggested products based on the user's search intent.
- **relatedSearches** (array): Contains a list of object items with alternate search terms and links.
- **searchMetadata** (object): Contains nested data such as the original query and result counts.
- **sponsoredProducts** (null): List of products that are paid advertisements.

For nested objects like `searchMetadata`, the schema includes `query` (string), `totalResults` (number), and `searchUrl` (string). `relatedSearches` items contain `searchTerm` and `url`.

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

The scraper follows a structured workflow to ensure high-quality data extraction:
1. **Initialization**: Uses `puppeteer-extra` with the `StealthPlugin` to hide automation footprints and bypass basic detection.
2. **Navigation**: Navigates to the specified Kroger search URL via the ScrapeOps Residential Proxy gateway (`residential-proxy.scrapeops.io:8181`).
3. **Extraction**: Once the page loads, the script uses `Cheerio` to parse the static HTML content. This hybrid approach (Puppeteer for loading, Cheerio for parsing) provides a significant performance boost over standard browser-only extraction.
4. **Data Processing**: Extracted fields are passed through a `DataPipeline` class which handles duplicate detection (using a Set) and saves data in a JSONL format to prevent data loss in case of crashes.
5. **Persistence**: The results are saved to a file named with a unique timestamp to avoid overwriting previous runs.

## Error Handling & Troubleshooting

The scraper includes several mechanisms to handle issues:
- **Max Retries**: Configured to retry failed requests up to 3 times.
- **Timeouts**: A generous timeout of 180 seconds is set to account for slow proxy responses.
- **Duplicate Prevention**: Re-scraped items are automatically filtered out via the `DataPipeline`.
- **Selector Fragility**: If selectors fail to find data, the `extractData` function wraps the logic in a try-catch block to prevent the entire script from crashing.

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
- [Playwright - Product Search](./node/playwright/product_search/README.md)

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