"""Check domains for registration expiry, SSL days left and e-mail security (SPF/DMARC).

    pip install "apify-client>=3"
    APIFY_TOKEN=... python check_domains.py example.com github.com
"""
import os
import sys

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("sugared_ship/domain-checker").call(run_input={"domains": sys.argv[1:] or ["example.com"]})
for row in client.dataset(run.default_dataset_id).iterate_items():
    print(f"{row['domain']:30} expires in {row.get('daysToExpiry')} days, SSL {row.get('sslDaysLeft')} days left, "
          f"issues: {', '.join(row.get('issues') or []) or 'none'}")
