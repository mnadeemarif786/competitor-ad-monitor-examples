# Use the ad monitors from Claude, ChatGPT, Cursor or any MCP client

The Actors run through [Apify's MCP server](https://docs.apify.com/mcp), so an AI assistant can look up a competitor's ads and work with the results.
They run with limited permissions, which the MCP server requires.

## 1. Add the server to your client

Pick the Actors you want as tools with the `tools` parameter. This loads all four plus the tool that reads results:

```text
https://mcp.apify.com?tools=muhammadnadeemarif/competitor-ad-monitor,muhammadnadeemarif/meta-ad-library-monitor,muhammadnadeemarif/google-ads-transparency-monitor,muhammadnadeemarif/linkedin-ad-library-monitor,get-dataset-items
```

Client configuration (Claude Desktop, Cursor, VS Code and most other clients use this shape):

```json
{
  "mcpServers": {
    "ad-monitor": {
      "url": "https://mcp.apify.com?tools=muhammadnadeemarif/competitor-ad-monitor,muhammadnadeemarif/meta-ad-library-monitor,muhammadnadeemarif/google-ads-transparency-monitor,muhammadnadeemarif/linkedin-ad-library-monitor,get-dataset-items"
    }
  }
}
```

On first use the browser opens so you can sign in to Apify (OAuth), so no token goes into the file.
In claude.ai, add the same URL under Settings > Connectors > Add custom connector.
The [MCP configurator](https://mcp.apify.com/) writes the configuration for other clients.

Each Actor becomes a tool named `muhammadnadeemarif--<actor-name>`, for example `muhammadnadeemarif--google-ads-transparency-monitor`.

## 2. Example prompts

- "Get the Google ads that nike.com and adidas.com are running in the US and compare their headlines."
- "Which Facebook ads of Shopify have been running the longest? Summarise the angles they use."
- "Pull the LinkedIn ads of Gong and Salesloft and list the offers and calls to action they push."
- "Check HubSpot and Salesforce on Facebook, Google and LinkedIn in monitor mode with monitorId 'crm' and tell me what is new since last week."
- "Which countries does zalando.com show its Google ads in, and which ads have the most EU impressions?"

## 3. Keep costs predictable

- Ask the assistant to set `maxAdsPerCompetitor` (for example 20) for quick looks.
- The pay-per-event prices are on each Actor's Store page. A typical two-competitor check costs a few cents.
- To cap a run's cost, also load the generic `call-actor` tool (`tools=...,call-actor`): it accepts `maxTotalChargeUsd` in `callOptions`.
