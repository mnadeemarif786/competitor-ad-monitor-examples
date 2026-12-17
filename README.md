# Competitor Ad Monitor: Facebook Ad Library, Google Ads Transparency Center, LinkedIn & Microsoft (Bing) Ad Library API (no login)

[![Competitor Ad Monitor on Apify](https://img.shields.io/badge/Apify%20Store-Competitor%20Ad%20Monitor-1f6feb)](https://apify.com/muhammadnadeemarif/competitor-ad-monitor)
[![Facebook Ad Library](https://img.shields.io/badge/Apify%20Store-Meta%20Ad%20Library-0866ff)](https://apify.com/muhammadnadeemarif/meta-ad-library-monitor)
[![Google Ads Transparency](https://img.shields.io/badge/Apify%20Store-Google%20Ads%20Transparency-34a853)](https://apify.com/muhammadnadeemarif/google-ads-transparency-monitor)
[![LinkedIn Ad Library](https://img.shields.io/badge/Apify%20Store-LinkedIn%20Ad%20Library-0a66c2)](https://apify.com/muhammadnadeemarif/linkedin-ad-library-monitor)
[![Microsoft Ad Library](https://img.shields.io/badge/Apify%20Store-Microsoft%20(Bing)%20Ad%20Library-00a4ef)](https://apify.com/muhammadnadeemarif/microsoft-ad-library-monitor)

See every ad your competitors run on **Facebook, Instagram, Google (Search, YouTube, Display), LinkedIn and Bing**, as JSON, CSV or Excel, from the public ad libraries. Run it once to export the ads, or on a schedule to get only the **new, changed and stopped** ads since the last run.

This repo has code examples, sample output and ready-made use cases for five [Apify](https://apify.com) Actors. You don't need a Facebook, Google, LinkedIn or Microsoft account.

## The Actors

| Actor | Reads | Best for |
|---|---|---|
| [Competitor Ad Monitor](https://apify.com/muhammadnadeemarif/competitor-ad-monitor) | Meta Ad Library + Google Ads Transparency Center + LinkedIn Ad Library + Microsoft Ad Library | one feed of all competitor ads on all four networks |
| [Facebook Ad Library Scraper & Monitor](https://apify.com/muhammadnadeemarif/meta-ad-library-monitor) | Meta Ad Library (Facebook, Instagram, Messenger, Threads, WhatsApp, Audience Network) | ad copy, creatives, landing pages, days running |
| [Google Ads Transparency Center Scraper & Monitor](https://apify.com/muhammadnadeemarif/google-ads-transparency-monitor) | Google Ads Transparency Center | ads by domain: text ad copy, images, videos, countries, EU impressions |
| [LinkedIn Ad Library Scraper & Monitor](https://apify.com/muhammadnadeemarif/linkedin-ad-library-monitor) | LinkedIn Ad Library | B2B ads by company: copy, format, CTA, impressions by country (EU) |
| [Microsoft Ad Library Scraper & Monitor](https://apify.com/muhammadnadeemarif/microsoft-ad-library-monitor) | Microsoft Ad Library (Bing, EU/EEA ads) | Bing ads by advertiser: copy, landing page, dates, impressions, country split, who paid |

## Video tutorials

Step-by-step walkthroughs in the Apify Console, no code needed:

- [How to Track Competitor Ads on Meta, Google & LinkedIn (No Code)](https://youtu.be/crykpOZPrAk)
- [Facebook Ad Library Scraper: Export Any Brand's Ads (No Code)](https://youtu.be/FXR98ZpOnwk)
- More on the [Arfinity Nexus YouTube channel](https://www.youtube.com/@ArfinityNexus)

## What you get for each ad

`competitor`, `network`, `changeStatus` (NEW, CHANGED, UNCHANGED, STOPPED), `isActive`, `advertiserName`, `format`, `headline`, `bodyText`, `ctaText`, `landingUrl`, `displayUrl`, `imageUrls`, `videoUrls`, `platforms`, `regions`, `startDate`, `lastShownDate`, `daysRunning`, `impressions`, `variantsCount`, `adUrl`.

Real rows from test runs on 11 December 2026 (media URLs are signed and expire after a while):

- [sample-output/meta-facebook-instagram-ads.json](sample-output/meta-facebook-instagram-ads.json): Airtable and HubSpot ads, running for 173 to 261 days
- [sample-output/google-ads.json](sample-output/google-ads.json): Nike Search ads with headline, description, countries and EU impressions
- [sample-output/linkedin-ads.json](sample-output/linkedin-ads.json): Atlassian ads with copy, CTA and images

```json
{
  "competitor": "Nike",
  "network": "google",
  "advertiserName": "Nike Retail BV",
  "format": "TEXT",
  "headline": "Nike CH - Online Store",
  "bodyText": "The Official Website. Home Of Everything Nike. Shop The Latest Releases.",
  "landingUrl": "https://nike.com",
  "startDate": "2021-10-25",
  "lastShownDate": "2026-12-11",
  "daysRunning": 1874,
  "regions": ["US", "GB", "DE", "FR", "IN", "CH", "ES", "SE", "..."],
  "impressions": "175000-200000",
  "adUrl": "https://adstransparency.google.com/advertiser/AR18378488041124659201/creative/CR02281612109399719937?region=US"
}
```

## Quick start

**No code:** open an Actor in Apify Store, type your competitors (a name, a domain or a LinkedIn company URL), click Start, and download the ads as CSV, Excel or JSON. Or open one of the [25 ready-made examples](USE-CASES.md).

**API (one request):**

```bash
curl -X POST "https://api.apify.com/v2/acts/muhammadnadeemarif~google-ads-transparency-monitor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{ "competitors": [{ "name": "Nike", "domain": "nike.com" }], "maxAdsPerCompetitor": 30 }'
```

More: [examples/api](examples/api/README.md) (curl, CSV export, all networks).

**Python:** [examples/python](examples/python) (apify-client 3.x)

- `export_google_ads.py nike.com adidas.com` writes the Google ads of both domains to CSV.
- `export_facebook_ads.py Shopify Canva` writes the Facebook and Instagram ads of both brands to CSV and prints each brand's longest-running ads.
- `weekly_change_feed.py` prints what HubSpot and Salesforce changed on Facebook, Google and LinkedIn since the last run.

**Node.js:** [examples/node/facebook_ads.mjs](examples/node/facebook_ads.mjs) lists a brand's longest-running Facebook and Instagram ads.

**AI assistants (MCP):** [examples/mcp](examples/mcp/README.md) shows how to let Claude, ChatGPT, Cursor or VS Code look up competitor ads through Apify's MCP server.

## Input

| Field | Example | Meaning |
|---|---|---|
| `competitors` | `[{ "name": "Nike", "domain": "nike.com", "linkedinCompanyUrl": "https://www.linkedin.com/company/nike" }]` | a name, or an object with exact identifiers: `facebookPageUrl` / `facebookPageId`, `domain` / `googleAdvertiserIds`, `linkedinCompanyUrl` / `linkedinCompanyId`, `microsoftAdvertiserIds` |
| `networks` | `["meta", "google", "linkedin", "microsoft"]` | all-in-one Actor only |
| `country` | `"US"`, `"GB"`, `"ALL"` | where the ads ran |
| `mode` | `"snapshot"` or `"monitor"` | monitor = only changes since the last run with the same `monitorId` |
| `monitorId` | `"client-a"` | one name per watch list |
| `maxAdsPerCompetitor` | `50` | cap per competitor and network, newest first |
| `activeOnly` | `true` | only ads running now |
| `slackWebhookUrl` | `https://hooks.slack.com/...` | optional summary in Slack after each run |

## Monitor mode: a weekly change feed

Schedule a run (Apify Console > Schedules, or the API) with `"mode": "monitor"`. The first run reports every ad as NEW. After that each run returns only:

- **NEW**: an ad that started since the last run
- **CHANGED**: new copy, creative or landing page
- **STOPPED**: an ad that is no longer running

That makes it a cheap alert feed: you pay per ad returned, so a quiet week costs little.

## Pricing (pay per event, no subscription)

| Actor | Per competitor checked (per 50 ads scanned) | Per ad returned | Per run that reads Meta |
|---|---|---|---|
| Competitor Ad Monitor | $0.008 per network | $0.0009 | $0.07 |
| Facebook & Instagram | $0.01 | $0.0006 | $0.07 |
| Google Ads Transparency | $0.004 | $0.0008 | – |
| LinkedIn Ad Library | $0.006 | $0.0015 | – |
| Microsoft (Bing) Ad Library | $0.01 | $0.0025 | – |

Example: 2 Google domains with 30 ads each cost at most about $0.06. Apify's free plan includes monthly platform credit, and you can cap any run with "Maximum cost per run".

## FAQ

**Is there an official API for these ad libraries?**
Meta's Ad Library API needs identity confirmation and a developer app, and outside the EU it returns only ads about social issues, elections or politics. Google has no official API for searching the Ads Transparency Center; its public BigQuery dataset covers advertisers that served ads in the EEA or Turkey. LinkedIn's ad transparency APIs need an application and approval. Microsoft has a public Ad Library API, but it covers EU/EEA ads only and allows about 8 ad detail requests a minute; the Microsoft Actor handles the paging and rate limit for you. The other Actors read the same public library pages anyone can open, for any country, without an account.

**Do I need a Facebook, Google, LinkedIn or Microsoft login?**
No. Only public ad library data is read, and no personal data.

**Can I see competitors' ad spend and targeting?**
The libraries show impressions ranges for ads shown in the EU (Google, LinkedIn and Microsoft) and for political ads. Microsoft also lists the share of impressions per country, the targeting used and who paid for each ad. For ads shown in the EU, LinkedIn also lists part of the targeting (languages, locations and which audience categories were used), and the LinkedIn Actor returns it in `targeting`. Spend of ordinary commercial ads is not public, so no tool can read it from the libraries.

**How do I find a competitor's best ads?**
Sort by `daysRunning`. Ads that keep running for months are usually the ones that pay off. See the [longest-running Facebook ads](https://apify.com/muhammadnadeemarif/meta-ad-library-monitor/examples/longest-running-facebook-ads) example.

**Why are some Google text ads without a headline?**
Google keeps some text ads only as an image of the ad. Those rows have the image in `imageUrls` and an empty `headline`.

## Links

- [All 25 ready-made examples](USE-CASES.md)
- [Video tutorials on YouTube](https://www.youtube.com/@ArfinityNexus)
- [Author on Apify](https://apify.com/muhammadnadeemarif)
- Questions and feature requests: the Issues tab of each Actor in Apify Store, or this repo's issues.

## License

The examples in this repo are MIT licensed. The Actors themselves are run on Apify under Apify's terms.
