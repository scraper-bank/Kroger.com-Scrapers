# Kroger Scrapers - Python

[![Python](https://img.shields.io/badge/Python-3.7+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](../LICENSE)
[![ScrapeOps](https://img.shields.io/badge/ScrapeOps-Integrated-orange.svg)](https://scrapeops.io)

Comprehensive Python-based web scrapers for Kroger.com using BeautifulSoup, Playwright, and Selenium to extract product data, search results, and category listings.

This repository provides a robust suite of Python scrapers designed to extract high-quality data from Kroger. Utilizing industry-standard frameworks like BeautifulSoup, Playwright, and Selenium, these tools allow you to programmatically collect product details, pricing, and search results while navigating Kroger's dynamic web architecture. Whether you need high-speed HTTP requests or full browser automation, these scrapers are optimized for reliability and performance.

## 📊 What Data You Can Scrape

These Python scrapers extract data from Kroger.com:

*   **Product Data**: Extract comprehensive details from individual product pages, including SKU, pricing, descriptions, nutritional information, and image URLs.
*   **Product Search**: Scrape search engine results pages (SERPs) for specific keywords to monitor competitor pricing and product availability.
*   **Product Category**: Automatically crawl through category and sub-category pages to map out entire product catalogs.

## 📁 Scraper Structure

Each scraper type in the Kroger repository follows this structure:

```
{framework}/
├── product_data/
│   ├── scraper/
│   │   └── kroger_scraper_product_v1.py
│   ├── example/
│   │   └── product.json
│   └── README.md
├── product_search/
│   ├── scraper/
│   │   └── kroger_scraper_product_search_v1.py
│   ├── example/
│   │   └── product_search.json
│   └── README.md
├── product_category/
│   ├── scraper/
│   │   └── kroger_scraper_product_category_v1.py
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

- **Multiple Framework Support**: BeautifulSoup, Playwright, Selenium
- **Production-Ready**: Battle-tested scrapers with error handling and retry logic
- **Anti-Bot Protection**: Optional ScrapeOps support that may help with proxy rotation and request optimization
- **Comprehensive Data Extraction**: Product data, search results, and category listings
- **JSONL Output Format**: Efficient, line-by-line JSON output for easy processing
- **Well-Documented**: Detailed READMEs for each scraper with examples and troubleshooting
- **Active Maintenance**: Regular updates to handle Kroger's changing HTML structure

## 📋 Requirements

- **Python**: Python 3.7 or higher
- **pip**: pip
- **ScrapeOps API Key**: Free tier available at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
- **Virtual Environment** (recommended): For dependency isolation

## 🎯 Quick Start

1. **Choose a framework** based on your needs (see comparison below)
2. **Navigate to the framework directory** and follow its README for setup
3. **Get your ScrapeOps API key** from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

For framework-specific setup and usage, see:
- [BeautifulSoup](./BeautifulSoup/README.md)
- [Playwright](./playwright/README.md)
- [Selenium](./selenium/README.md)

## 📚 Supported Frameworks

| Framework | Type | Best For | Performance | Complexity | JavaScript Support |
|-----------|------|----------|-------------|------------|-------------------|
| BeautifulSoup | HTTP | Static content, Speed | Fast | Easy | No |
| Playwright | Browser | Modern SPAs, Interaction | Medium | Medium | Yes |
| Selenium | Browser | Legacy support, Complex UI | Slow | Medium | Yes |

### Framework Documentation

- **BeautifulSoup**: [README](./BeautifulSoup/README.md) | [Official Docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- **Playwright**: [README](./playwright/README.md) | [Official Docs](https://playwright.dev/)
- **Selenium**: [README](./selenium/README.md) | [Official Docs](https://www.selenium.dev/documentation/)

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

Choosing the right tool depends on your specific scale and the data you need from Kroger:

*   **Use BeautifulSoup** if you need high performance and are scraping pages where the data is present in the initial HTML source (SSR). It is the most cost-effective and fastest method.
*   **Use Playwright** for modern scraping needs. It is faster than Selenium and handles Kroger's JavaScript-heavy elements (like dynamic pricing or inventory updates) with ease.
*   **Use Selenium** if you have existing infrastructure built on it or require specific legacy browser support.
*   **Performance Considerations**: Browser-based tools (Playwright/Selenium) consume significantly more CPU and RAM. If you are scraping millions of pages, try to find an API endpoint or static HTML version first using BeautifulSoup.

## ⚠️ Common Issues & Solutions

*   **Installation Problems**: Ensure you have updated `pip` and are using a virtual environment (`venv`). For Playwright, remember to run `playwright install` to download the required browser binaries.
*   **Dependency Conflicts**: Use the provided `requirements.txt` in each framework folder to ensure compatible versions of libraries like `requests` or `urllib3`.
*   **Anti-bot Blocking**: Kroger uses sophisticated bot detection. If you receive 403 Forbidden errors, integrate the ScrapeOps Proxy SDK to rotate headers and IPs.
*   **Selector Changes**: Retail sites like Kroger frequently update their CSS classes. If data comes back empty, check if the HTML tags in the `scraper/` files match the current website structure.
*   **Browser Automation Challenges**: If using Playwright/Selenium, ensure you handle "Lazy Loading" by scrolling down the page to trigger data fetching.

## 🔗 Alternative Implementations

This repository also provides Node.js implementations:

- [Node.js Scrapers](../node/README.md)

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
- **BeautifulSoup**: [https://www.crummy.com/software/BeautifulSoup/bs4/doc/](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- **Playwright**: [https://playwright.dev/](https://playwright.dev/)
- **Selenium**: [https://www.selenium.dev/documentation/](https://www.selenium.dev/documentation/)

### External Resources
- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Python Documentation**: https://docs.python.org/3/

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