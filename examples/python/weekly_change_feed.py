"""Print what your competitors changed in their ads since the last run (Facebook, Instagram, Google, LinkedIn).

Run it on a schedule (cron, GitHub Actions or an Apify schedule). The first run reports every ad as NEW;
later runs report only NEW, CHANGED and STOPPED ads.

Usage:
    pip install -r requirements.txt
    export APIFY_TOKEN=...
    python weekly_change_feed.py
"""
import os
from collections import Counter
from decimal import Decimal

from apify_client import ApifyClient

ACTOR = 'muhammadnadeemarif/competitor-ad-monitor'

COMPETITORS = [
    {'name': 'HubSpot', 'domain': 'hubspot.com', 'linkedinCompanyUrl': 'https://www.linkedin.com/company/hubspot'},
    {'name': 'Salesforce', 'domain': 'salesforce.com', 'linkedinCompanyUrl': 'https://www.linkedin.com/company/salesforce'},
]


def main() -> None:
    client = ApifyClient(os.environ['APIFY_TOKEN'])
    run = client.actor(ACTOR).call(
        run_input={
            'competitors': COMPETITORS,
            'networks': ['meta', 'google', 'linkedin'],
            'mode': 'monitor',
            'monitorId': 'crm-competitors',   # one name per watch list
            'maxAdsPerCompetitor': 50,
        },
        max_total_charge_usd=Decimal('1.00'),
    )
    status = getattr(run.status, 'value', run.status) if run else None
    if status != 'SUCCEEDED':
        raise SystemExit(f'The run ended with status {status}.')

    changes = list(client.dataset(run.default_dataset_id).iterate_items())
    print(Counter((ad['competitor'], ad['network'], ad['changeStatus']) for ad in changes))
    for ad in changes:
        text = ad.get('headline') or ad.get('bodyText') or ''
        print(f"{ad['changeStatus']:<10} {ad['competitor']:<12} {ad['network']:<9} {text[:70]!r}  {ad['adUrl']}")


if __name__ == '__main__':
    main()
