# Boats.net OEM Marine & Outboard Parts Price, Stock & Fitment Python API (`boats-net-api`)

Official Python client for the **[Boats.net OEM Marine & Outboard Parts Scraper](https://apify.com/faultcodewiki/boats-net-scraper)** on Apify.

Batch-extract live OEM marine dealer pricing, retail MSRP discounts, real-time warehouse stock status ("In Stock" / ship-out lead times), superseded part numbers, and outboard engine fitment data from **Boats.net** (Yamaha, Mercury, Suzuki, Honda, Evinrude, Johnson, MerCruiser, Tohatsu, and more) without managing proxies or anti-bot bypasses.

---

## Key Features

- **Bulk Marine OEM Lookup:** Query dozens or hundreds of outboard and sterndrive OEM part numbers in a single batch run.
- **Dealer Price & MSRP Tracking:** Extract live sale prices, MSRP, savings percentages, and stock availability for eBay/Amazon marine parts repricing or marina service shops.
- **Superseded Part Detection:** Automatically capture updated/replacement OEM marine part numbers and engine compatibility details.
- **Zero Anti-Bot Maintenance:** Runs directly on Apify cloud infrastructure—no local browser drivers or residential proxies required.

---

## Installation

```bash
pip install boats-net-api
```

---

## Quick Start

1. Get your free Apify API token from **[Apify Console -> Settings -> Integrations](https://console.apify.com/settings/integrations)**.
2. View or test the actor here: **[faultcodewiki/boats-net-scraper](https://apify.com/faultcodewiki/boats-net-scraper)**.

```python
from boats_net_api import BoatsNetClient

# Initialize with your Apify API Token
client = BoatsNetClient(api_token="apify_api_YOUR_TOKEN_HERE")

# Batch-check OEM marine & outboard part numbers
results = client.search_parts([
    "69J-13440-04-00",
    "35-8M0162829",
    "15400-PFB-014"
])

for item in results:
    print(item)
```

---

## No-Code / Excel Export Option

Prefer not to write Python code? Run bulk Boats.net marine part lookups directly in your browser and download **Excel (XLSX), CSV, or JSON**:

- **Apify Store (Direct Run):** https://apify.com/faultcodewiki/boats-net-scraper
- **OEM Parts Web Portal:** https://parts.faultcodewiki.com

---

## Related Industrial & OEM Parts Tools

- **PartSouq OEM Auto Parts Scraper:** https://apify.com/faultcodewiki/partsouq-scraper
- **MISUMI USA Industrial Parts & BOM Scraper:** https://apify.com/faultcodewiki/misumi-usa-scraper
- **Partzilla Powersports OEM Scraper:** https://apify.com/faultcodewiki/partzilla-scraper
