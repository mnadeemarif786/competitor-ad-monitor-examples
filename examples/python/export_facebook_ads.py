"""Export a brand's Facebook and Instagram ads from the Meta Ad Library to CSV.

Usage:
    python export_facebook_ads.py Shopify Canva

Needs APIFY_TOKEN in the environment and apify-client 3.x (see requirements.txt).
"""
import csv
import os
import sys
from decimal import Decimal

from apify_client import ApifyClient

ACTOR = 'muhammadnadeemarif/meta-ad-library-monitor'
COLUMNS = ['competitor', 'advertiserName', 'format', 'headline', 'bodyText', 'ctaText',
           'landingUrl', 'platforms', 'startDate', 'daysRunning', 'variantsCount', 'adUrl']

brands = sys.argv[1:] or ['Shopify']
client = ApifyClient(os.environ['APIFY_TOKEN'])

run = client.actor(ACTOR).call(
    run_input={
        'competitors': [{'name': b} for b in brands],   # or {'name': ..., 'facebookPageUrl': ...}
        'country': 'US',              # or GB, DE, ... or ALL
        'mode': 'snapshot',
        'maxAdsPerCompetitor': 50,
    },
    max_total_charge_usd=Decimal('0.50'),   # the run stops before it costs more than this
)
status = getattr(run.status, 'value', run.status) if run else None
if status != 'SUCCEEDED':
    sys.exit(f'The run ended with status {status}.')

rows = list(client.dataset(run.default_dataset_id).iterate_items())
with open('facebook_ads.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction='ignore')
    writer.writeheader()
    for ad in rows:
        writer.writerow({**ad, 'platforms': ' '.join(ad.get('platforms') or [])})
print(f'{len(rows)} ads written to facebook_ads.csv\n')

# The three longest-running ads per brand
for brand in brands:
    ads = [a for a in rows if a.get('competitor') == brand]
    ads.sort(key=lambda a: a.get('daysRunning') or 0, reverse=True)
    print(f'{brand}: {len(ads)} ads')
    for a in ads[:3]:
        print(f"  {a.get('daysRunning')} days  {a.get('format')}  {a.get('headline') or ''}")
