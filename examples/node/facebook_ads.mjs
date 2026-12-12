// Get a brand's active Facebook and Instagram ads from the Meta Ad Library, longest-running first.
// Ads that run for months are usually the ones that work.
//
//   npm install
//   APIFY_TOKEN=... node facebook_ads.mjs Shopify
import { ApifyClient } from 'apify-client';

const brand = process.argv[2] ?? 'Shopify';
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('muhammadnadeemarif/meta-ad-library-monitor').call(
    {
        competitors: [brand], // a name is looked up; or pass { name, facebookPageUrl } for an exact page
        country: 'US',
        maxAdsPerCompetitor: 100,
    },
    { maxTotalChargeUsd: 0.5 }, // hard cap on what this run may cost
);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.sort((a, b) => (b.daysRunning ?? 0) - (a.daysRunning ?? 0));

for (const ad of items.slice(0, 10)) {
    console.log(`${String(ad.daysRunning).padStart(4)} days  ${ad.format.padEnd(9)} ${(ad.bodyText ?? '').slice(0, 80)}`);
    console.log(`          ${ad.adUrl}`);
}
console.log(`${items.length} active ads of ${brand}`);
