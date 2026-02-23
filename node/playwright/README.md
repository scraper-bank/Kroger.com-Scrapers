# Kroger Scrapers - Playwright (Node.js)

Efficiently extract product data, search results, and category listings from Kroger using Playwright and Node.js. This suite of scrapers provides a robust solution for navigating Kroger's dynamic web interface to gather high-quality grocery data at scale.

## Overview

This directory contains Node.js scrapers built with **Playwright**.

## Available Scrapers

- [Product Category](./product_category/README.md)
- [Product Data](./product_data/README.md)
- [Product Search](./product_search/README.md)

## Why Playwright?

Playwright is a modern, high-performance automation library that is exceptionally well-suited for scraping modern web applications like Kroger. Unlike traditional HTTP clients, Playwright operates as a real browser, allowing it to execute JavaScript, handle complex UI interactions, and manage dynamic content loading seamlessly.

**Key Features and Capabilities:**
- **Auto-waiting Logic:** Playwright automatically waits for elements to be actionable, significantly reducing flakiness caused by asynchronous data loading.
- **Headless & Headed Modes:** Easily switch between headless mode for production efficiency and headed mode for debugging and visual verification.
- **Cross-Browser Consistency:** Built to work across Chromium, Firefox, and WebKit, ensuring reliable performance regardless of the underlying engine.
- **Isolation via Browser Contexts:** Playwright can create multiple isolated browser contexts (similar to incognito windows) within a single browser instance, improving performance and resource management.
- **Network Interception:** Ability to monitor or block specific network requests (like images or trackers) to speed up scraping and reduce bandwidth.

**When to use this stack:** Use Playwright when the target site relies heavily on client-side rendering (React/Vue), requires complex user interactions (like clicking "Load More" buttons), or employs sophisticated browser-fingerprinting techniques that simple HTML parsers cannot bypass.

## Prerequisites

- **Node.js**: Node.js 14 or higher
- **npm**: npm
- **ScrapeOps API Key**: For anti-bot protection (free tier available)

## Installation

1. Navigate to the specific scraper directory:
```bash
cd product_category  # or product_data, product_search
```

2. Install dependencies:
```bash
npm install playwright cheerio
```

3. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

4. Update the API key in the scraper file:
```node
API_KEY = 'YOUR-API-KEY'
```

## Anti-Bot Protection

All scrapers can integrate with **ScrapeOps** to help handle Kroger's anti-bot measures:
- Proxy rotation (may help reduce IP blocking)
- Request header optimization (can help reduce detection)
- Rate limiting management

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

**Free Tier Available**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

## Output Format

All scrapers output data in **JSONL format** (one JSON object per line):
- Each line represents one product/result
- Efficient for large datasets
- Easy to process line-by-line
- Can be imported into databases or data processing tools

Example output files:
- `kroger_com_product_category_page_scraper_data_20260114_120000.jsonl`
- `kroger_com_product_page_scraper_data_20260114_120000.jsonl`
- `kroger_com_product_search_page_scraper_data_20260114_120000.jsonl`

## Alternative Implementations

This repository provides multiple implementations for different use cases:

### Node.js Alternatives
- [Cheerio (Node.js)](../cheerio-axios/README.md)
- [Puppeteer (Node.js)](../puppeteer/README.md)

### Python Alternatives
- [BeautifulSoup (Python)](../../python/BeautifulSoup/README.md)
- [Selenium (Python)](../../python/selenium/README.md)
- [Playwright (Python)](../../python/playwright/README.md)

## Project Structure

```
playwright/
- product_category/
  - example-data/
    - product_category.json
  - README.md
  - scraper/
    - kroger_scraper_product_category_v1.js
- product_data/
  - example-data/
    - product_data.json
  - README.md
  - scraper/
    - kroger_scraper_product_data_v1.js
- product_search/
  - example-data/
    - product_search.json
  - README.md
  - scraper/
    - kroger_scraper_product_search_v1.js
```

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
3. **Handle Errors Gracefully**: Implement proper error handling and logging
4. **Validate URLs**: Ensure URLs are valid Kroger pages before scraping
5. **Update Selectors**: Kroger may change HTML structure; update selectors as needed
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early
7. **Handle Missing Data**: Some products may not have all fields; handle null values appropriately

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Playwright Documentation**: https://playwright.dev/
- **Example Outputs**: See `example/` folders in each scraper directory

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using these scrapers.