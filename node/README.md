# Kroger Scrapers - Node.js

[![Node.js](https://img.shields.io/badge/Node.js-14+-339933?logo=node.js&logoColor=white)](https://nodejs.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](../LICENSE)
[![ScrapeOps](https://img.shields.io/badge/ScrapeOps-Integrated-orange.svg)](https://scrapeops.io)

Efficient Node.js scrapers for Kroger.com using Cheerio, Playwright, and Puppeteer to extract product data, search results, and category listings.

This repository provides a robust suite of Node.js web scrapers designed to extract high-quality data from Kroger. Utilizing powerful frameworks like Cheerio for speed and Playwright/Puppeteer for handling dynamic content, these tools enable seamless extraction of product details, pricing, and inventory information. Whether you need to monitor competitors or aggregate grocery data, these scrapers offer production-ready solutions with integrated anti-bot support.

## 📊 What Data You Can Scrape

These Node.js scrapers extract data from Kroger.com:

*   **Product Data**: Extract comprehensive details for individual items, including SKU, description, pricing, nutritional facts, and image URLs.
*   **Product Search**: Scrape search result pages to gather lists of products, rankings, and basic details based on specific keywords.
*   **Product Category**: Navigate through grocery departments and aisles to collect all products listed within specific categories.

## 📁 Scraper Structure

Each scraper type in the Kroger repository follows this structure:

```
{framework}/
├── product_data/
│   ├── scraper/
│   │   └── kroger_scraper_product_v1.js
│   ├── example/
│   │   └── product.json
│   └── README.md
├── product_search/
│   ├── scraper/
│   │   └── kroger_scraper_product_search_v1.js
│   ├── example/
│   │   └── product_search.json
│   └── README.md
├── product_category/
│   ├── scraper/
│   │   └── kroger_scraper_product_category_v1.js
│   ├── example/
│   │   └── product_category.json
│   └── README.md
├── reviews/          # Coming soon
└── sellers/          # Coming soon
```

Each scraper directory contains:
- `scraper/` - Implementation files
- `example/` - Sample JSON output files
- `README.md` - Detailed documentation for that scraper

## 🚀 Features

- **Multiple Framework Support**: Cheerio, Playwright, Puppeteer
- **Production-Ready**: Battle-tested scrapers with error handling and retry logic
- **Anti-Bot Protection**: Optional ScrapeOps support that may help with proxy rotation and request optimization
- **Comprehensive Data Extraction**: Product data, search results, and category listings
- **JSONL Output Format**: Efficient, line-by-line JSON output for easy processing
- **Well-Documented**: Detailed READMEs for each scraper with examples and troubleshooting
- **Active Maintenance**: Regular updates to handle Kroger's changing HTML structure

## 📋 Requirements

- **Node.js**: Node.js 14 or higher
- **npm**: npm
- **ScrapeOps API Key**: Free tier available at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
- **Virtual Environment** (recommended): For dependency isolation

## 🎯 Quick Start

1. **Choose a framework** based on your needs (see comparison below)
2. **Navigate to the framework directory** and follow its README for setup
3. **Get your ScrapeOps API key** from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

For framework-specific setup and usage, see:
- [Cheerio](./cheerio-axios/README.md)
- [Playwright](./playwright/README.md)
- [Puppeteer](./puppeteer/README.md)

## 📚 Supported Frameworks

| Framework | Type | Best For | Performance | Complexity | JavaScript Support |
|-----------|------|----------|-------------|------------|-------------------|
| Cheerio | HTTP Library | Fast, static data extraction | Very Fast | Easy | No |
| Playwright | Browser Automation | Modern web apps, SPAs | Medium | Medium | Yes |
| Puppeteer | Browser Automation | Chrome-specific automation | Medium | Medium | Yes |

### Framework Documentation

- **Cheerio**: [README](./cheerio-axios/README.md) | [Official Docs](https://cheerio.js.org/)
- **Playwright**: [README](./playwright/README.md) | [Official Docs](https://playwright.dev/)
- **Puppeteer**: [README](./puppeteer/README.md) | [Official Docs](https://pptr.dev/)

## 🛡️ Anti-Bot Protection

All scrapers can integrate with **ScrapeOps** to help handle Kroger's anti-bot measures:

- **Proxy Rotation**: May help distribute requests across multiple IP addresses
- **Request Header Optimization**: May optimize headers to reduce detection
- **Rate Limiting Management**: Built-in rate limiting and retry logic

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

**Free Tier Available**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

Get your API key at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

## 📦 Output Format

All scrapers output data in **JSONL format** (one JSON object per line):

- **Efficient**: Each line is a complete JSON object
- **Streamable**: Process line-by-line without loading entire file
- **Database-Friendly**: Easy to import into databases
- **Large Dataset Support**: Handles millions of records efficiently

Example output file: `kroger_com_product_page_scraper_data_20260114_120000.jsonl`

## 🤔 Choosing the Right Framework

Choosing the right tool depends on your specific Kroger scraping requirements:

*   **Use Cheerio (HTTP)** if you need high performance and the data is available in the initial HTML response. It is significantly faster and uses fewer resources but cannot execute JavaScript.
*   **Use Playwright or Puppeteer (Browser)** when dealing with dynamic content, such as pricing that loads only after a zip code is entered or content that requires scrolling. Playwright is generally recommended for its modern API and better multi-browser support.
*   **Performance Considerations**: Browser automation consumes more CPU and RAM. If you are scraping millions of pages, try to optimize with Cheerio first.
*   **Complexity**: Cheerio is straightforward for developers familiar with jQuery-like syntax. Playwright/Puppeteer require managing browser lifecycles and async wait times.

## ⚠️ Common Issues & Solutions

*   **Anti-Bot Blocking**: Kroger uses sophisticated bot detection. If you receive 403 Forbidden errors, ensure you are using the ScrapeOps integration to rotate proxies and headers.
*   **Selector Changes**: E-commerce sites frequently update their DOM. If data returns as `null`, check the `scraper/` files and update the CSS selectors.
*   **Zip Code Localization**: Kroger displays different prices/availability based on location. Ensure your scraper handles store selection or cookies if localized data is required.
*   **Memory Leaks**: When using Puppeteer/Playwright, always ensure `browser.close()` is called in a `finally` block to prevent hanging processes.
*   **Dependency Conflicts**: If `npm install` fails, ensure you are using the recommended Node.js version (14+) and try clearing your `node_modules`.

## 🔗 Alternative Implementations

This repository also provides Python implementations:

- [Python Scrapers](../python/README.md)

## 📖 Best Practices

1. **Use Virtual Environments**: Isolate dependencies per project
2. **Respect Rate Limits**: Use appropriate delays and concurrency settings
3. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
4. **Handle Errors Gracefully**: Implement proper error handling and logging
5. **Validate URLs**: Ensure URLs are valid Kroger pages before scraping
6. **Update Selectors Regularly**: Kroger may change HTML structure
7. **Test Regularly**: Test scrapers regularly to catch breaking changes early
8. **Handle Missing Data**: Some products may not have all fields; handle null values appropriately
9. **Browser Management**: For browser automation, ensure proper cleanup and resource management
10. **Use JSONL Format**: Efficient for large datasets and streaming processing

## 📚 Resources & Documentation

### Framework Documentation
- **Cheerio**: [https://cheerio.js.org/](https://cheerio.js.org/)
- **Playwright**: [https://playwright.dev/](https://playwright.dev/)
- **Puppeteer**: [https://pptr.dev/](https://pptr.dev/)

### External Resources
- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Node.js Documentation**: https://nodejs.org/docs/

### Project Resources
- **Root README**: [../README.md](../README.md) - Overview of all implementations
- **Framework READMEs**: See individual framework directories for specific guides
- **Scraper READMEs**: See individual scraper directories for detailed documentation

## ⚖️ License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Kroger's Terms of Service and robots.txt when using these scrapers.

See [LICENSE](../LICENSE) for full license details.

## ⚠️ Disclaimer

This software is provided for educational and commercial purposes. Users are responsible for ensuring their use complies with:

- Kroger's Terms of Service
- Kroger's robots.txt
- Applicable laws and regulations
- Rate limiting and respectful scraping practices

The authors and contributors are not responsible for any misuse of this software.