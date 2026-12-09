"""Turn PDF links into clean Markdown files (headings, lists, tables), e.g. for RAG pipelines.

    pip install "apify-client>=3"
    APIFY_TOKEN=... python pdf_to_markdown.py https://arxiv.org/pdf/1706.03762
"""
import os
import re
import sys

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
urls = sys.argv[1:] or ["https://arxiv.org/pdf/1706.03762"]
run = client.actor("sugared_ship/pdf-text-extractor").call(run_input={"urls": urls})
for row in client.dataset(run.default_dataset_id).iterate_items():
    if row.get("markdown"):
        name = re.sub(r"[^a-zA-Z0-9]+", "-", row["url"])[-60:].strip("-") + ".md"
        open(name, "w", encoding="utf-8").write(row["markdown"])
        print("saved", name, row.get("pageCount"), "pages")
    elif row.get("error"):
        print(row["url"], "-", row["error"])
