# Sugared Ship Tools - data APIs for web pages, PDF files, domains and app reviews

Five APIs with their own example repository: Python, Node.js, cURL and an n8n workflow, tested before publishing.

| API and examples | What it does | Free plan |
|---|---|---|
| [Website to Markdown API](https://github.com/netfileyjs-arch/website-to-markdown-api) | A web page or a whole docs site as clean Markdown, with chunks for RAG | 300 requests / month |
| [PDF Merge and Split API](https://github.com/netfileyjs-arch/pdf-merge-split-api) | Join up to 20 PDF files with page ranges, or split one | 100 requests / month |
| [PDF Compress API](https://github.com/netfileyjs-arch/pdf-compress-api) | Shrink a PDF to a target size in KB, text stays sharp | 100 requests / month |
| [App Store Reviews API](https://github.com/netfileyjs-arch/app-store-reviews-api) | App Store reviews, app details, search and top charts of any country | 1,000 requests / month |
| [Disposable Email Check API](https://github.com/netfileyjs-arch/disposable-email-check-api) | Disposable e-mail check and signup risk score without SMTP, plus WHOIS, DNS and SSL | 1,000 requests / month |

Try three of them in the browser without a key: [web page to Markdown](https://rapid.152-69-237-176.sslip.io/?utm_source=github&utm_campaign=markdown#markdown), [signup e-mail check](https://rapid.152-69-237-176.sslip.io/?utm_source=github&utm_campaign=domain#email), [Shopify store info](https://rapid.152-69-237-176.sslip.io/?utm_source=github&utm_campaign=shop#shop).

## More tools on Apify

Small, reliable data tools you can run from the browser, from your code (Python, JavaScript, cURL) or from an AI agent (MCP).
You pay only for results (pay-per-event), with no subscription. Paid Apify plans get 10-50% off.
All tools run on [Apify](https://apify.com): you need a free Apify account and its API token.

| Tool | What it does | Price | Status |
|---|---|---|---|
| [Apple App Store Scraper](https://apify.com/sugared_ship/app-store-scraper) | App Store app details, reviews and top charts in 150+ countries | $0.25 / 1,000 reviews | [![status](https://apify.com/actor-badge?actor=sugared_ship/app-store-scraper)](https://apify.com/sugared_ship/app-store-scraper) |
| [Broken Link Checker](https://apify.com/sugared_ship/broken-link-checker) | Find dead links, 404s and broken images across a whole site | $0.50 / 1,000 links checked | [![status](https://apify.com/actor-badge?actor=sugared_ship/broken-link-checker)](https://apify.com/sugared_ship/broken-link-checker) |
| [Bulk Domain Checker](https://apify.com/sugared_ship/domain-checker) | WHOIS/RDAP expiry, DNS, SSL days left, SPF/DMARC for many domains | $1.50 / 1,000 domains | [![status](https://apify.com/actor-badge?actor=sugared_ship/domain-checker)](https://apify.com/sugared_ship/domain-checker) |
| [Image to Text OCR](https://apify.com/sugared_ship/image-to-text-ocr) | OCR text, QR codes and barcodes from images (29 languages) | $2.50 / 1,000 images | [![status](https://apify.com/actor-badge?actor=sugared_ship/image-to-text-ocr)](https://apify.com/sugared_ship/image-to-text-ocr) |
| [Naver Blog Scraper](https://apify.com/sugared_ship/naver-blog-archive) | Archive Naver blog posts as text, Markdown and images | $2 / 1,000 posts | [![status](https://apify.com/actor-badge?actor=sugared_ship/naver-blog-archive)](https://apify.com/sugared_ship/naver-blog-archive) |
| [PDF Text Extractor](https://apify.com/sugared_ship/pdf-text-extractor) | PDF to text, clean Markdown and tables, OCR for scanned pages | $2 / 1,000 PDFs | [![status](https://apify.com/actor-badge?actor=sugared_ship/pdf-text-extractor)](https://apify.com/sugared_ship/pdf-text-extractor) |
| [Website SEO Audit](https://apify.com/sugared_ship/seo-site-audit) | Crawl a site and get an on-page SEO report for every page | $4 / 1,000 pages | [![status](https://apify.com/actor-badge?actor=sugared_ship/seo-site-audit)](https://apify.com/sugared_ship/seo-site-audit) |
| [Shopify & WooCommerce Products Scraper + Price Monitor](https://apify.com/sugared_ship/shopify-woocommerce-products) | All products, prices, variants and stock from Shopify/WooCommerce stores | $0.70 / 1,000 products | [![status](https://apify.com/actor-badge?actor=sugared_ship/shopify-woocommerce-products)](https://apify.com/sugared_ship/shopify-woocommerce-products) |
| [Website Screenshot](https://apify.com/sugared_ship/website-screenshot) | Full-page, mobile or element screenshots as PNG, JPEG or PDF | $5 / 1,000 screenshots | [![status](https://apify.com/actor-badge?actor=sugared_ship/website-screenshot)](https://apify.com/sugared_ship/website-screenshot) |

All tools: [apify.com/sugared_ship](https://apify.com/sugared_ship)

## Quick start (Python)

```bash
pip install "apify-client>=3"
export APIFY_TOKEN=...   # Apify Console -> Settings -> API & Integrations
python examples/check_domains.py example.com github.com
```

Every tool works the same way: send an input, get a list of result rows (JSON, CSV or Excel).

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("sugared_ship/domain-checker").call(run_input={"domains": ["example.com", "github.com"]})
for row in client.dataset(run.default_dataset_id).iterate_items():
    print(row["domain"], row["daysToExpiry"], row["sslDaysLeft"], row["issues"])
```

More examples: [examples/](examples/)

## Use them from an AI agent (MCP)

Add this MCP server to Claude, Cursor, VS Code or any MCP client and your agent can run every tool:

```
https://mcp.apify.com?tools=sugared_ship/app-store-scraper,sugared_ship/broken-link-checker,sugared_ship/domain-checker,sugared_ship/image-to-text-ocr,sugared_ship/naver-blog-archive,sugared_ship/pdf-text-extractor,sugared_ship/seo-site-audit,sugared_ship/shopify-woocommerce-products,sugared_ship/website-screenshot
```

## One-call recipes (cURL)

`run-sync-get-dataset-items` starts the tool, waits and returns the results in one HTTP request.

### Apple App Store Scraper

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~app-store-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"appIds": ["https://apps.apple.com/us/app/notion-notes-tasks-ai/id1232780281"], "countries": ["us"]}'
```

Get App Store app details, user reviews and top charts for any of 150+ countries. [Open in Apify Store](https://apify.com/sugared_ship/app-store-scraper)

### Broken Link Checker

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~broken-link-checker/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"startUrls": [{"url": "https://crawlee.dev"}], "maxPagesPerSite": 20, "maxLinksPerSite": 500}'
```

Crawl a website and check every link and image on it. [Open in Apify Store](https://apify.com/sugared_ship/broken-link-checker)

### Bulk Domain Checker

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~domain-checker/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"domains": ["apify.com", "example.com", "expired.badssl.com"]}'
```

Check many domains at once: registration and expiry date (RDAP/WHOIS), registrar, DNS records (A, AAAA, MX, NS, TXT, CAA), SSL certificate issuer and days left,... [Open in Apify Store](https://apify.com/sugared_ship/domain-checker)

### Image to Text OCR

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~image-to-text-ocr/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"urls": ["https://raw.githubusercontent.com/tesseract-ocr/test/main/testing/phototest.tif", "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/EAN_auf_einer_Teepackung.jpg/1280px-EAN_auf_einer_Teepackung.jpg"]}'
```

Read the text in images (photos, scans, screenshots, receipts, signs) with OCR in 29 languages, plus QR codes and barcodes. [Open in Apify Store](https://apify.com/sugared_ship/image-to-text-ocr)

### Naver Blog Scraper

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~naver-blog-archive/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"blogs": ["yubunamnote"]}'
```

Archive every post of a Naver blog (네이버 블로그), single post URLs or keyword search results. [Open in Apify Store](https://apify.com/sugared_ship/naver-blog-archive)

### PDF Text Extractor

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~pdf-text-extractor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"urls": ["https://arxiv.org/pdf/1706.03762"]}'
```

Extract text, clean Markdown (headings, lists, tables), tables as rows and metadata from PDF links. [Open in Apify Store](https://apify.com/sugared_ship/pdf-text-extractor)

### Website SEO Audit

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~seo-site-audit/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"startUrls": [{"url": "https://crawlee.dev"}]}'
```

Crawl any website and get an on-page SEO report for every page: titles, meta descriptions, H1s, canonicals, noindex, broken pages, redirects, thin content, missing... [Open in Apify Store](https://apify.com/sugared_ship/seo-site-audit)

### Shopify & WooCommerce Products Scraper + Price Monitor

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~shopify-woocommerce-products/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"startUrls": [{"url": "https://www.nalgene.com"}]}'
```

Get every product from any Shopify or WooCommerce store: prices, sale prices, variants, stock, SKUs, images, descriptions. [Open in Apify Store](https://apify.com/sugared_ship/shopify-woocommerce-products)

### Website Screenshot

```bash
curl -X POST "https://api.apify.com/v2/acts/sugared_ship~website-screenshot/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'Content-Type: application/json' -d '{"urls": ["https://apify.com", "https://www.wikipedia.org"]}'
```

Take screenshots of many web pages at once: full page or one screen, desktop, tablet or phone size, one element by CSS selector, PNG, JPEG or PDF. [Open in Apify Store](https://apify.com/sugared_ship/website-screenshot)

## All REST APIs on RapidAPI

Plain HTTPS with a RapidAPI key. The free plan stops at its limit, so there is no surprise bill. Every page starts with cURL, Python and Node.js examples.

| API | Free requests / month | PRO: price / requests a month |
|---|---|---|
| [Website to Markdown - Clean Text for LLM & RAG](https://rapidapi.com/sugared-ship-tools-api/api/website-to-markdown-clean-text-for-llm-rag) | 300 | $5.99 / 10,000 |
| [PDF Merge & Split API - Page Ranges, Duplex Printing](https://rapidapi.com/sugared-ship-tools-api/api/pdf-merge-split-api-page-ranges-duplex-printing) | 100 | $4.99 / 5,000 |
| [PDF Compressor - Target File Size, Sharp Text](https://rapidapi.com/sugared-ship-tools-api/api/pdf-compressor-target-file-size-sharp-text) | 100 | $4.99 / 5,000 |
| [App Store Scraper - Apps, Reviews, Charts](https://rapidapi.com/sugared-ship-tools-api/api/app-store-scraper-apps-reviews-charts) | 1,000 | $4.99 / 25,000 |
| [Domain Checker - WHOIS, SSL, DNS, DMARC](https://rapidapi.com/sugared-ship-tools-api/api/domain-checker-whois-ssl-dns-dmarc) | 1,000 | $4.99 / 25,000 |
| [SEO Audit - Website Crawler & Page Checker](https://rapidapi.com/sugared-ship-tools-api/api/seo-audit-website-crawler-page-checker) | 300 | $7.99 / 5,000 |
| [Broken Link Checker](https://rapidapi.com/sugared-ship-tools-api/api/broken-link-checker8) | 300 | $7.99 / 5,000 |
| [Shopify WooCommerce Products & Prices](https://rapidapi.com/sugared-ship-tools-api/api/shopify-woocommerce-products-prices) | 300 | $5.99 / 10,000 |
| [Social Media Post Generator - AI posts from any URL](https://rapidapi.com/sugared-ship-tools-api/api/social-media-post-generator-ai-posts-from-any-url) | 100 | $9.99 / 2,000 |

How the post generator works: [write-up on dev.to](https://dev.to/js_y_5b0d1a8c23972e708ee1/turn-one-blog-post-into-ready-posts-for-x-linkedin-instagram-and-reddit-with-one-api-call-59o9).

## Also as agent skills on Agensi

Prefer to run the checks inside Claude Code, Cursor or Codex without an Apify account? The same tools are packaged as SKILL.md agent skills on Agensi. They run locally, need no API keys, and refuse private network addresses.

| Skill | What your agent does with it | Price |
|---|---|---|
| [Bulk Domain Expiry, SSL & Email Security Checker](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/bulk-domain-expiry-ssl-email-security-checker&utm_source=github) | Registration expiry, SSL, DNS, HTTPS and SPF/DMARC for many domains, with a "fix first" list | $5 |
| [Website SEO Audit with Broken Link Finder](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/website-seo-audit-with-broken-link-finder&utm_source=github) | Crawls a site, scores technical SEO, lists broken links and the top fixes | $9 |
| [Website Tech Stack Lookup with Evidence](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/website-tech-stack-lookup-with-evidence&utm_source=github) | CMS, analytics, hosting, CDN and 350+ technologies for one or many sites, each with the evidence that proves it | $5 |
| [Bulk Domain Name Availability Checker](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/bulk-domain-name-availability-checker&utm_source=github) | Checks name ideas across many endings against official registries (RDAP/WHOIS): available, taken (with registrar and expiry) or pending delete | $5 |
| [Bulk URL Status & Redirect Checker](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/bulk-url-status-redirect-checker&utm_source=github) | Checks many URLs or a whole sitemap: status, every redirect hop, final URL, loops, and the noindex/canonical tags that keep pages out of Google | $4.99 |
| [Website to Clean Markdown for RAG](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/website-to-clean-markdown-for-rag&utm_source=github) | Turns web pages or a whole docs site into clean Markdown without menus, ads or cookie banners, ready for RAG or an LLM to read | $5 |
| [PDF Text & Table Extractor](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/pdf-text-table-extractor&utm_source=github) | Pulls clean text, Markdown tables and metadata out of local PDFs, whole folders or PDF links, with optional OCR for scanned pages | $5 |
| [Merge & Deduplicate CSV/Excel Files](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/merge-deduplicate-csv-excel-files&utm_source=github) | Merges CSV, Excel, JSON files and Google Sheets into one table, removes duplicates by any column, fills gaps and filters rows | $5 |
| [Bulk Image Downloader & Converter](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/bulk-image-downloader-converter&utm_source=github) | Converts, resizes and compresses whole folders of images (HEIC, JPG, PNG, WebP, AVIF) or downloads every image from web pages and link lists | $4.99 |
| [Website to DESIGN.md and Tailwind Theme](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/website-to-design-md-and-tailwind-theme&utm_source=github) | Turns a website address into a DESIGN.md for your coding agent, plus design tokens and a Tailwind v4 theme, read from the site's real CSS | $4.99 |
| [Shopify ID Order Audit (January 18, 2027 change)](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/shopify-id-order-audit-january-18-2027-change&utm_source=github) | Finds code in your Shopify app or integration that relies on IDs going up or being numbers, with file, line and fix, grouped by the date it matters | $4.99 |
| [Website Brand Kit: Logos, Colors & Fonts](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/website-brand-kit-logos-colors-fonts&utm_source=github) | Turns a website address into a folder with the logo files (SVG or PNG), favicons, brand colors with hex codes, fonts and social profiles, each with where it was found | $4.99 |
| [Google Workspace AI Access Audit (Feb 2027 rule)](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/google-workspace-ai-access-audit-feb-2027-rule&utm_source=github) | Finds where your code reaches Gmail, Drive and Calendar data, which of those places AI code can reach, and which calls have no tool in Google's MCP servers | $4.99 |
| [Hacker News Brand Mention Monitor](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/hacker-news-brand-mention-monitor&utm_source=github) | Finds Hacker News posts and comments that mention your product, link to your site or name a competitor, grouped by thread, with questions and new mentions marked | $4.99 |
| [Phone Number Validator & E.164 Formatter for CSV/Excel](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/phone-number-validator-e-164-formatter-for-csv-excel&utm_source=github) | Checks the phone column of a CSV or Excel file on your own computer and adds E.164 format, country, line type and duplicate marks as new columns in a copy | $4.99 |
| [Real or Fake AI Bots: Server Log Check](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/real-or-fake-ai-bots-server-log-check&utm_source=github) | Checks your access logs to see which GPTBot, ChatGPT, ClaudeBot, Perplexity and Googlebot visits are genuine, using the address lists their owners publish, and which real ones your site refuses | $4.99 |
| [Amazon SP-API Removal Audit (Orders v0 ends Mar 27, 2027)](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/amazon-sp-api-removal-audit-orders-v0-ends-mar-27-2027&utm_source=github) | Finds the places in your code that use Amazon Selling Partner API parts that are gone or go away on March 27, 2027, by file and line, with the replacement | $4.99 |
| [Compare Excel & CSV Files: Color-Marked Change Report](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/compare-excel-csv-files-color-marked-change-report&utm_source=github) | Compares two versions of an Excel or CSV table on your own computer and returns a marked workbook with changed cells (old and new values), added rows and removed rows | $4.99 |
| [Split Excel & CSV into Files by Column, Formatting Kept](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/skills/split-excel-csv-into-files-by-column-formatting-kept&utm_source=github) | Splits one Excel or CSV table into a file or sheet per customer, region or month, keeps the Excel formatting and checks every row against the source | $4.99 |

The first three together: [Website Health Kit bundle](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/bundles/website-health-kit-domains-ssl-seo-tech-stack&utm_source=github) ($14 instead of $19).

More skills: [Sugared Ship Tools on Agensi](https://agensi.io/r/SUGAREDSHIPTOOLS?to=/creators/sugared-ship-tools&utm_source=github)

## Feedback

Found a bug or need a feature? Open an issue here or on the tool's Issues tab in Apify Store.

## License

The examples in this repository are MIT licensed.
