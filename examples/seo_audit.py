"""Crawl a website and print the pages with the most SEO issues.

    pip install "apify-client>=3"
    APIFY_TOKEN=... python seo_audit.py https://example.com
"""
import os
import sys

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
url = sys.argv[1] if len(sys.argv) > 1 else "https://crawlee.dev"
run = client.actor("sugared_ship/seo-site-audit").call(run_input={"startUrls": [{"url": url}], "maxPagesPerSite": 30})
pages = [r for r in client.dataset(run.default_dataset_id).iterate_items() if r.get("type") == "page"]
for p in sorted(pages, key=lambda r: -(r.get("issueCount") or 0))[:10]:
    print(p["url"], "-", "; ".join(p.get("issues") or []))
