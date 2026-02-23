# Kroger Product Data Scraper - Cheerio (Node.js)

This specialized Kroger scraper efficiently extracts detailed product information using Node.js, Axios, and Cheerio. Designed for high-performance data collection, it leverages the ScrapeOps Proxy API to bypass anti-bot protections and reliably retrieve structured product attributes such as pricing, availability, and detailed specifications.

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

- **Product Identification**: Product Name (string), Product ID (string), and URL.
- **Pricing & Inventory**: Currency (string), Availability status (string), and Price/Discount data.
- **Media Assets**: Images (array of objects with URLs and alt text) and Videos (array).
- **Product Details**: Full Description (string), Category (string), and Brand (string).
- **Technical Data**: Specifications (array), Features (array), and Serial Numbers (array).
- **Ratings & Reviews**: Aggregate Rating (number/null) and individual Reviews (array).
- **Seller Information**: Seller Name (string) and Seller Rating.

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
cd node/cheerio-axios/product_data
```

2. Edit the URLs in `scraper/kroger_scraper_product_data_v1.js`:

```javascript
// In kroger_scraper_product_data_v1.js
const url = "https://example.com/product";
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

- Product Detail Pages: `https://www.kroger.com/p/product-name/identifier`
- URLs with fulfillment parameters: `https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027?fulfillment=PICKUP`
- Base Domain: `https://www.kroger.com`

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

- **aggregateRating** (null): The average star rating for the product.
- **availability** (string): Current stock status (e.g., in_stock).
- **brand** (null): The manufacturer or brand name of the product.
- **category** (null): The product category or breadcrumb path.
- **currency** (string): The currency code (e.g., USD).
- **description** (string): Detailed product marketing text and information.
- **features** (array): List of key product highlights or bullet points.
- **images** (array): List of objects containing `url` and `alt_text` for product photos.
- **name** (string): The full title of the product.
- **preDiscountPrice** (null): The original price before any sales or coupons.
- **price** (null): The current selling price.
- **productId** (string): The unique Kroger identifier (GTIN/UPC).
- **reviews** (array): List of user-submitted reviews.
- **seller** (object): Details about the merchant (defaults to Kroger).
- **serialNumbers** (array): List of associated serial or identification numbers.
- **specifications** (array): Technical details like weight, dimensions, or ingredients.
- **url** (string): The direct canonical link to the product page.
- **videos** (array): List of product-related video links.

### Field Details
The `seller` object contains nested fields including `name`, `rating`, and `url`. The `images` array contains objects with `url` (the direct link to the image asset) and `alt_text`.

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

This scraper uses a static extraction approach combined with proxy rotation. It utilizes **Axios** to send HTTP requests to the ScrapeOps Proxy API, which then fetches the HTML from Kroger. Once the HTML is returned, **Cheerio** (a fast, flexible implementation of core jQuery) is used to parse the document. 

The scraper specifically targets structured data embedded in the HTML, such as JSON-LD or specific CSS selectors for product IDs, prices, and images. It includes a `DataPipeline` class that manages duplicate detection and handles incremental writing to a JSONL file, ensuring that the scraper remains memory-efficient even when processing large lists of URLs.

## Error Handling & Troubleshooting

If you encounter issues:
- **Empty Fields**: Kroger frequently updates its DOM. Check if CSS selectors in the `extractData` function need updating.
- **403 Forbidden**: This usually indicates the scraper has been detected. Ensure your ScrapeOps API key is active and consider enabling "Residential Proxies" in your ScrapeOps dashboard.
- **Timeouts**: Increase the `CONFIG.timeout` value if the target pages are slow to respond.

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

- [Playwright - Product Data](./node/playwright/product_data/README.md)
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