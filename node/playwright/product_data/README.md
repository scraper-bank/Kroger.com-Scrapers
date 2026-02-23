# Kroger Product Data Scraper - Playwright (Node.js)

This specialized Playwright scraper is designed to extract comprehensive product information from Kroger.com. Using Node.js and the Playwright-extra framework with Stealth plugins, it effectively captures structured data including pricing, availability, and detailed product specifications while navigating Kroger's web interface.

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

- **Product Name**: Full title of the item (string)
- **Pricing**: Current retail price (number) and pre-discount price if available
- **Identifiers**: Product ID and GTIN/Serial Numbers (array of objects)
- **Availability**: Stock status (e.g., "out_of_stock", "in_stock")
- **Ratings**: Aggregate rating value and total review count
- **Media**: High-resolution product images with alt text (array) and videos
- **Categorization**: Brand name and product category path
- **Descriptions**: Full product descriptions and feature lists
- **Seller Info**: Seller name, rating, and store URL

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install playwright playwright-extra puppeteer-extra-plugin-stealth cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/playwright/product_data
```

2. Edit the URLs in `scraper/kroger_scraper_product_data_v1.js`:

```javascript
// In kroger_scraper_product_data_v1.js
const url = "https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027";
```

3. Run the scraper:

```bash
node kroger_scraper_product_data_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Kroger_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.kroger.com/p/[product-name]/[product-id]`
- `https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027?fulfillment=PICKUP`
- General Kroger product detail pages containing structured schema or standard product selectors.

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps proxy configuration
const PROXY_CONFIG = {
    server: 'http://residential-proxy.scrapeops.io:8181',
    username: 'scrapeops',
    password: API_KEY
};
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
| `aggregateRating` | object | Object containing ratingValue and reviewCount |
| `availability` | string | Current stock status |
| `brand` | string | Manufacturer or brand name |
| `category` | null | Product category breadcrumbs (if available) |
| `currency` | string | ISO currency code (e.g., USD) |
| `description` | string | Full text product description |
| `features` | array | List of product highlights or bullet points |
| `images` | array | Array of objects containing image URLs and alt text |
| `name` | string | The display name of the product |
| `preDiscountPrice` | null | Original price before sales/coupons |
| `price` | number | Current purchase price |
| `productId` | string | Unique Kroger product identifier |
| `reviews` | array | List of individual customer reviews |
| `seller` | object | Information about the merchant (Kroger or 3rd party) |
| `serialNumbers` | array | Identification codes like GTIN or UPC |
| `specifications` | array | Technical details and attributes |
| `url` | string | The source URL of the product page |
| `videos` | array | List of product video links |

### Field Descriptions

- **aggregateRating** (object): Contains numeric rating and total count.
- **availability** (string): Usually "in_stock" or "out_of_stock".
- **brand** (string): The brand associated with the product.
- **category** (null): Placeholder for hierarchical category data.
- **currency** (string): The currency used for the price (USD).
- **description** (string): The marketing text describing the item.
- **features** (array): Key selling points extracted from the page.
- **images** (array): Collection of image objects with 'url' and 'alt_text'.
- **name** (string): The primary title of the product.
- **preDiscountPrice** (null): Populated if a "was" price is detected.
- **price** (number): The active price the user pays.
- **productId** (string): Internal SKU or ID used by Kroger.
- **reviews** (array): Individual review data if present on the page.
- **seller** (object): Details including store name and rating.
- **serialNumbers** (array): Standard industry identifiers like GTIN.
- **specifications** (array): Table-based data or technical specs.
- **url** (string): The canonical URL scraped.
- **videos** (array): Links to hosted product videos.

### Field Details
- **Images**: Nested structure: `[{"url": "...", "alt_text": "..."}]`.
- **Seller**: Nested structure: `{"name": "Kroger", "rating": null, "url": "..."}`.
- **Serial Numbers**: Usually includes GTIN values used for inventory tracking.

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

This scraper uses **Playwright** with the **Stealth Plugin** to launch a headless Chromium browser that mimics real user behavior. It navigates to the specified Kroger product URL and waits for the page content to load. 

Once the page is ready, the HTML is passed to **Cheerio** for fast and efficient parsing. The scraper specifically looks for JSON-LD structured data and standard HTML selectors to extract product details. It includes a `DataPipeline` class that manages data flow, prevents duplicate entries during a session, and saves results line-by-line into a JSONL file to ensure data integrity even if the process is interrupted.

## Error Handling & Troubleshooting

- **Timeout Errors**: Kroger pages can be heavy. The script includes a 180-second timeout. If you experience timeouts, check your proxy connection or increase the `timeout` in the `CONFIG` object.
- **Empty Fields**: If fields like `price` are missing, Kroger may be detecting the scraper. Ensure the `StealthPlugin` is active and you are using ScrapeOps residential proxies.
- **Selectors Breaking**: Sites like Kroger update their UI frequently. If extraction fails, inspect the page to see if class names have changed and update the `extractData` function.

### Debugging

Enable detailed logging:

```javascript
// Enable debug logging
console.log('Debug mode enabled');
console.log('Current URL being processed:', url);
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
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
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
- **Scraper Code**: See `scraper/kroger_scraper_product_data_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.