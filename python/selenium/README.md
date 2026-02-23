# Kroger Scrapers - Selenium (Python)

Efficiently extract product, category, and search data from Kroger using Python and Selenium. This suite of scrapers is designed to handle dynamic content and complex web elements found on the Kroger website using industry-standard browser automation.

## Overview

This directory contains Python scrapers built with **Selenium**.

## Available Scrapers

- [Product Category](./product_category/README.md)
- [Product Data](./product_data/README.md)
- [Product Search](./product_search/README.md)

## Why Selenium?

Selenium is a powerful browser automation framework that is particularly well-suited for scraping modern, JavaScript-heavy websites like Kroger. Unlike static scrapers, Selenium operates a real browser instance, allowing it to interact with the page exactly like a human user would.

**Key Features and Capabilities:**
- **JavaScript Execution**: Kroger uses dynamic rendering to load price data and inventory levels; Selenium executes this JavaScript automatically to ensure all data is visible before extraction.
- **User Interaction**: Easily simulate clicks, scrolls, and form inputs to navigate through paginated results or trigger "Load More" buttons.
- **Infinite Scroll Handling**: Selenium can programmatically scroll to the bottom of pages to trigger lazy-loading of product images and descriptions.
- **Wait Mechanisms**: Built-in Explicit and Implicit waits allow the scraper to pause until specific elements (like product prices) are rendered, increasing reliability.

**When to use this stack:**
You should choose the Selenium stack over BeautifulSoup when the data you need is generated dynamically via JavaScript or when you need to bypass simple client-side tracking. While it has a higher resource overhead than static libraries, its ability to render the full DOM makes it the most robust choice for complex retail sites.

## Prerequisites

- **Python**: Python 3.7 or higher
- **pip**: pip
- **ScrapeOps API Key**: For anti-bot protection (free tier available)

## Installation

1. Navigate to the specific scraper directory:
```bash
cd product_category  # or product_data, product_search
```

2. Install dependencies:
```bash
pip install selenium beautifulsoup4
```

3. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

4. Update the API key in the scraper file:
```python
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

### Python Alternatives
- [BeautifulSoup (Python)](../BeautifulSoup/README.md)
- [Playwright (Python)](../playwright/README.md)

### Node.js Alternatives
- [Cheerio (Node.js)](../../node/cheerio-axios/README.md)
- [Playwright (Node.js)](../../node/playwright/README.md)
- [Puppeteer (Node.js)](../../node/puppeteer/README.md)

## Project Structure

```
selenium/
- product_category/
  - example-data/
    - product_category.json
  - README.md
  - scraper/
    - kroger_scraper_product_category_v1.py
- product_data/
  - example-data/
    - product_data.json
  - README.md
  - scraper/
    - kroger_scraper_product_data_v1.py
- product_search/
  - example-data/
    - product_search.json
  - README.md
  - scraper/
    - kroger_scraper_product_search_v1.py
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
- **Selenium Documentation**: https://www.selenium.dev/documentation/
- **Example Outputs**: See `example/` folders in each scraper directory

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using these scrapers.