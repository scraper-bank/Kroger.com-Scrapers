# Kroger Product Data Scraper - Puppeteer (Node.js)

This specialized Kroger scraper is designed to extract deep product information from Kroger.com using Node.js and the Puppeteer automation framework. By leveraging Puppeteer-extra-plugin-stealth and ScrapeOps residential proxies, it efficiently bypasses anti-bot detections to collect high-quality grocery data including pricing, availability, and detailed product specifications.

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

- **Product Identity**: Name (string), Product ID (string), and Brand (string)
- **Pricing & Inventory**: Current Price (number), Pre-discount Price (number), Currency (string), and Availability status
- **Media**: High-resolution Images (array of objects with URLs and alt text) and Videos (array)
- **Categorization**: Product Category and Description (string)
- **Technical Specs**: Serial Numbers/GTIN (array), Features (array), and Specifications (array)
- **Seller Info**: Seller Name, Rating, and Store URL
- **Social Proof**: Aggregate Ratings and Reviews (array)

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install puppeteer-extra puppeteer-extra-plugin-stealth cheerio puppeteer
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/puppeteer/product_data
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
- General Kroger product detail pages.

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
| `aggregateRating` | null | null value |
| `availability` | string | String value |
| `brand` | null | null value |
| `category` | null | null value |
| `currency` | string | String value |
| `description` | string | String value |
| `features` | array | Array |
| `images` | array | Array of objects |
| `name` | string | String value |
| `preDiscountPrice` | null | null value |
| `price` | null | null value |
| `productId` | string | String value |
| `reviews` | array | Array |
| `seller` | object | Object containing nested fields |
| `serialNumbers` | array | Array of objects |
| `specifications` | array | Array |
| `url` | string | String value |
| `videos` | array | Array |

### Field Descriptions

- **aggregateRating** (null): The average user rating score.
- **availability** (string): Current stock status (e.g., in_stock).
- **brand** (null): The manufacturer or brand name of the product.
- **category** (null): The breadcrumb or category path for the item.
- **currency** (string): The currency code (e.g., USD).
- **description** (string): Detailed product marketing text and information.
- **features** (array): List of key product highlights or bullet points.
- **images** (array): List of objects containing image URLs and descriptive alt text.
- **name** (string): Full product title including weight/size if available.
- **preDiscountPrice** (null): The original price before any sales or coupons.
- **price** (null): The current checkout price.
- **productId** (string): Unique Kroger internal identifier.
- **reviews** (array): Individual customer review objects.
- **seller** (object): Details about the merchant providing the item.
- **serialNumbers** (array): Standard identifiers like GTIN or UPC.
- **specifications** (array): Detailed technical attributes or nutritional info.
- **url** (string): The canonical URL of the product page.
- **videos** (array): Links to hosted product videos.

### Field Details
- **images**: Array of objects: `{"alt_text": "string", "url": "string"}`.
- **seller**: Object containing `name`, `rating`, and `url`.
- **serialNumbers**: Array of objects: `{"type": "GTIN", "value": "0003338320027"}`.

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

This scraper uses **Puppeteer** with the **Stealth Plugin** to launch a headless browser instance that mimics human behavior. It navigates to the specified Kroger product URL, waits for the page to load, and then passes the raw HTML to **Cheerio** for lightning-fast parsing. 

The extraction logic uses robust CSS selectors to pull structured data from the DOM. A custom `DataPipeline` class manages the output, checking for duplicates and saving results incrementally to a JSONL file to ensure data integrity and low memory overhead. The integration with **ScrapeOps Residential Proxies** ensures that requests are routed through high-reputation IPs to maintain access to the site.

## Error Handling & Troubleshooting

- **Timeout Errors**: Kroger pages are media-heavy. If the scraper times out, increase the `CONFIG.timeout` value in the script.
- **Empty Data**: If selectors return null, Kroger may have updated their UI. Check if the page structure matches the selectors in `extractData`.
- **Blocked Requests**: If you receive 403 errors, ensure your ScrapeOps API key is active and you are using the residential proxy configuration.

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

This repository provides multiple implementations for scraping Kroger Product Data pages:

### Python Implementations

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Playwright - Product Data](./python/playwright/product_data/README.md)
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
- [Playwright - Product Data](./node/playwright/product_data/README.md)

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