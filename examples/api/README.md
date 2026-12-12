# REST API: one HTTP request, ads back as JSON

Every Actor can be run with one `POST` that waits for the run and returns the ads.
Get your API token in [Apify Console > Settings > API & Integrations](https://console.apify.com/settings/integrations).

| Actor | API ID |
|---|---|
| Competitor Ad Monitor (Facebook, Instagram, Google, LinkedIn) | `muhammadnadeemarif~competitor-ad-monitor` |
| Facebook & Instagram (Meta Ad Library) | `muhammadnadeemarif~meta-ad-library-monitor` |
| Google Ads Transparency Center | `muhammadnadeemarif~google-ads-transparency-monitor` |
| LinkedIn Ad Library | `muhammadnadeemarif~linkedin-ad-library-monitor` |

## LinkedIn ads of one company

```bash
curl -X POST \
  "https://api.apify.com/v2/acts/muhammadnadeemarif~linkedin-ad-library-monitor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
        "competitors": [{ "name": "HubSpot", "linkedinCompanyUrl": "https://www.linkedin.com/company/hubspot" }],
        "maxAdsPerCompetitor": 25
      }'
```

## Google ads of a domain, every country, as CSV

```bash
curl -X POST \
  "https://api.apify.com/v2/acts/muhammadnadeemarif~google-ads-transparency-monitor/run-sync-get-dataset-items?format=csv" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ "competitors": [{ "name": "Nike", "domain": "nike.com" }], "country": "ALL", "maxAdsPerCompetitor": 30 }' \
  -o nike-google-ads.csv
```

## All three ad libraries for several competitors

```bash
curl -X POST \
  "https://api.apify.com/v2/acts/muhammadnadeemarif~competitor-ad-monitor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
        "competitors": [
          { "name": "Notion",  "domain": "notion.so",  "linkedinCompanyUrl": "https://www.linkedin.com/company/notionhq" },
          { "name": "ClickUp", "domain": "clickup.com", "linkedinCompanyUrl": "https://www.linkedin.com/company/clickup-app" }
        ],
        "networks": ["meta", "google", "linkedin"],
        "maxAdsPerCompetitor": 20
      }'
```

## Notes

- `run-sync-get-dataset-items` waits up to 300 seconds. For bigger runs, start the run with `POST /v2/acts/{actor}/runs`, then read `GET /v2/datasets/{defaultDatasetId}/items` when it has finished. See the [Apify API reference](https://docs.apify.com/api/v2).
- Add `&format=csv`, `xlsx`, `xml` or `html` to get the ads in another format.
- To cap the cost of one run, add `&maxTotalChargeUsd=0.50` to the URL.
- In Windows PowerShell, use `curl.exe` and write the JSON body to a file (`-d "@input.json"`).
- Input fields: see the input tab of each Actor in Apify Store, or [the main README](../../README.md#input).
