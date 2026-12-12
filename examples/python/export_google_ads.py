"""Export a competitor's Google ads (Search, YouTube, Display) from the Google Ads Transparency Center to CSV.

Usage:
    pip install -r requirements.txt
    export APIFY_TOKEN=...            # Windows PowerShell: $env:APIFY_TOKEN = "..."
    python export_google_ads.py nike.com adidas.com

Writes google_ads.csv with one row per ad: headline, description, landing page, first and last shown dates,
days running, countries and (for ads shown in the EU) Google's impressions range.
"""
import csv
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient

ACTOR = 'muhammadnadeemarif/google-ads-transparency-monitor'
COLUMNS = [
    'competitor', 'advertiserName', 'format', 'headline', 'bodyText', 'landingUrl', 'startDate',
    'lastShownDate', 'daysRunning', 'regions', 'impressions', 'adUrl',
]


def main() -> None:
    domains = sys.argv[1:] or ['nike.com']
    client = ApifyClient(os.environ['APIFY_TOKEN'])

    run = client.actor(ACTOR).call(
        run_input={
            'competitors': [{'name': d.split('.')[0].title(), 'domain': d} for d in domains],
            'country': 'US',              # or ALL for every country
            'maxAdsPerCompetitor': 30,
        },
        max_total_charge_usd=Decimal('0.50'),   # hard cap on what this run may cost
    )
    status = getattr(run.status, 'value', run.status) if run else None
    if status != 'SUCCEEDED':
        sys.exit(f'The run ended with status {status}.')

    rows = list(client.dataset(run.default_dataset_id).iterate_items())
    with open('google_ads.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction='ignore')
        writer.writeheader()
        for ad in rows:
            ad['regions'] = ' '.join(ad.get('regions') or [])
            writer.writerow(ad)
    print(f'{len(rows)} ads written to google_ads.csv')


if __name__ == '__main__':
    main()
