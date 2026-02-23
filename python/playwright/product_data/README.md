# Kroger Product Data Scraper - Playwright (Python)

Automate the extraction of detailed product information from Kroger with this high-performance Playwright-based Python scraper. It efficiently captures pricing, availability, rich media, and nutritional metadata while utilizing ScrapeOps residential proxies to navigate anti-bot protections.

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

- **Product Identity**: Name (string), Product ID (string), and Brand (string/null)
- **Pricing & Currency**: Current price (number), Pre-discount price (number), and Currency (e.g., USD)
- **Stock Status**: Availability status (e.g., "in_stock")
- **Media**: Product images (array of objects containing URLs and alt text) and Videos (array)
- **Product Details**: Full description (string), Category (string/null), and Features (array)
- **Ratings**: Aggregate rating value, review count, and best rating (object)
- **Identifiers**: Serial numbers and GTINs (array of objects)
- **Seller Info**: Seller name, rating, and store URL (object)
- **Technical Specs**: Specifications and reviews (arrays)

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install playwright beautifulsoup4
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/playwright/product_data
```

2. Edit the URLs in `scraper/kroger_scraper_product_data_v1.py`:

```python
# In kroger_scraper_product_data_v1.py
url = "https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027"
```

3. Run the scraper:

```bash
python kroger_scraper_product_data_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Kroger_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.kroger.com/p/[product-name]/[product-id]`
- `https://www.kroger.com/p/fresh-strawberries-1-lb-clamshell/0003338320027?fulfillment=PICKUP`
- General Kroger product detail pages.
- Note: The scraper is optimized for the main `www.kroger.com` domain.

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
| `aggregateRating` | object | Object containing ratingValue, reviewCount, and bestRating |
| `availability` | string | Stock status (e.g., "in_stock") |
| `brand` | null | Brand name if available |
| `category` | null | Product category hierarchy |
| `currency` | string | Three-letter currency code (e.g., USD) |
| `description` | string | Full text product description |
| `features` | array | List of highlighted product features |
| `images` | array | Array of objects with 'url' and 'alt_text' |
| `name` | string | Full product display name |
| `preDiscountPrice` | null | Original price before sales/coupons |
| `price` | null | Current selling price |
| `productId` | string | Unique Kroger product identifier |
| `reviews` | array | List of individual customer reviews |
| `seller` | object | Details about the merchant (name, url, rating) |
| `serialNumbers` | array | Array of ID objects (e.g., GTIN, UPC) |
| `specifications` | array | Technical attributes and measurements |
| `url` | string | The direct URL of the scraped product |
| `videos` | array | List of product video URLs |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including the average star rating and total number of reviews.
- **availability** (string): Indicates if the item is "in_stock" or "out_of_stock".
- **brand** (null): The manufacturer or private label brand name.
- **category** (null): The breadcrumb or department path.
- **currency** (string): The currency used for pricing (defaults to USD).
- **description** (string): The long-form text describing the product.
- **features** (array): Contains a list of bulleted features from the page.
- **images** (array): Contains a list of object items, each with a high-resolution URL.
- **name** (string): The product title as shown on the page.
- **preDiscountPrice** (null): The "strikethrough" price used for discount calculation.
- **price** (null): The final price the consumer pays.
- **productId** (string): The 13-digit identifier used by Kroger.
- **reviews** (array): Contains a list of individual review objects.
- **seller** (object): Information regarding the store or 3rd party seller.
- **serialNumbers** (array): Contains a list of object items identifying the GTIN.
- **specifications** (array): Contains a list of technical specifications.
- **url** (string): The canonical URL of the product.
- **videos** (array): Contains a list of video assets.

### Field Details
- **images**: Each object in the array contains `url` (string) and `alt_text` (string).
- **serialNumbers**: Typically contains an object with `type: "GTIN"` and the numeric `value`.
- **seller**: Includes `name`, `rating`, and `url`.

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

This scraper uses **Playwright** to launch a headless browser instance that mimics a real user. It utilizes `playwright-stealth` to bypass basic bot detection by masking browser properties. 

1. **Navigation**: It navigates to the Kroger product URL using a residential proxy provided by ScrapeOps.
2. **Extraction**: Once the page loads, it uses a combination of CSS selectors and metadata parsing to extract data into a structured `ScrapedData` dataclass.
3. **Processing**: It includes a `DataPipeline` that checks for duplicate Product IDs to ensure data integrity.
4. **Persistence**: Extracted data is streamed into a `.jsonl` file, ensuring that even if the process is interrupted, previously scraped data is saved.
5. **Currency Detection**: Includes a helper utility to map symbols (like `$`) to ISO currency codes (USD).

## Error Handling & Troubleshooting

### Troubleshooting

- **Empty Fields**: Kroger often uses lazy-loading. If fields are null, try increasing the `wait_until` timeout in the Playwright goto settings.
- **Blocked Requests**: If you receive 403 errors, ensure your ScrapeOps API key is valid and that you are using the residential proxy endpoint.
- **Selector Changes**: E-commerce sites update their UI frequently. If extraction fails, inspect the page to see if the CSS classes for prices or titles have changed.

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

This repository provides multiple implementations for scraping Kroger Product Data pages:

### Python Implementations

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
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
- **Scraper Code**: See `scraper/kroger_scraper_product_data_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using this scraper.