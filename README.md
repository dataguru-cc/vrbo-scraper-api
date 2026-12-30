# Vrbo Scraper API

Scrape Vrbo with a JSON API. This repo has working Python examples for DataGuru's Vrbo scraper APIs: Vrbo Vacation Rentals Search, Vrbo Pricing & Availability and Vrbo Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Vrbo APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Vrbo Vacation Rentals Search](#vrbo-vacation-rentals-search) | Search vacation rentals, beach houses, and cabins on Vrbo with pricing and photos. | $0.0008 | [https://dataguru.cc/apis/vrbo-search/](https://dataguru.cc/apis/vrbo-search/) |
| [Vrbo Pricing & Availability](#vrbo-pricing-availability) | Get live rental rate quotes, cleaning fees, service fees, and date availability from Vrbo. | $0.0025 | [https://dataguru.cc/apis/vrbo-pricing-availability/](https://dataguru.cc/apis/vrbo-pricing-availability/) |
| [Vrbo Property Details](#vrbo-property-details) | Extract Vrbo rental property details, amenities, host badge, house rules, and room configurations. | $0.0008 | [https://dataguru.cc/apis/vrbo-details/](https://dataguru.cc/apis/vrbo-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/vrbo-scraper-api.git
cd vrbo-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py vrbo-search
```

## Examples

Every example covers all 3 Vrbo APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O vrbo.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Vrbo Vacation Rentals Search

Search vacation rentals, beach houses, and cabins on Vrbo with pricing and photos.

- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/vrbo-search/
- Documentation: https://dataguru.cc/documentation/vrbo-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City, destination, or region, e.g. Miami Beach |

**Response fields:** `destination`, `url`, `check_in`, `check_out`, `adults`, `total_results`, `properties`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/vrbo/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Miami"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "destination": "string",
  "url": "https://example.com/...",
  "check_in": "string",
  "check_out": "string",
  "adults": 0,
  "total_results": 0,
  "properties": [
    {
      "property_id": "1234567890",
      "url": "https://example.com/...",
      "title": "string",
      "property_type": "string",
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "pricing": {
        "nightly_rate": "string",
        "total_price": "string",
        "qualifier": "string",
        "fees_info": "string"
      },
      "space_info": "string",
      "badges": [
        "string"
      ],
      "thumbnail_url": "https://example.com/...",
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Vrbo Vacation Rentals Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Vrbo Pricing & Availability

Get live rental rate quotes, cleaning fees, service fees, and date availability from Vrbo.

- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/pricing-availability`
- Price: $0.0025 per successful request ($2.50 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/vrbo-pricing-availability/
- Documentation: https://dataguru.cc/documentation/vrbo-pricing-availability/

The examples find the `target` with [Vrbo Vacation Rentals Search](#vrbo-vacation-rentals-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `target` | string | yes | Destination or property ID |

**Response fields:** `area`, `url`, `check_in`, `check_out`, `adults`, `available_booking_dates`, `total_available_properties`, `properties`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/vrbo/pricing-availability" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "area": "string",
  "url": "https://example.com/...",
  "check_in": "string",
  "check_out": "string",
  "adults": 0,
  "available_booking_dates": [
    "string"
  ],
  "total_available_properties": 0,
  "properties": [
    {
      "property_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "property_type": "string",
      "space_info": "string",
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "pricing": {
        "nightly_rate": 0.0,
        "nightly_rate_display": "string",
        "cleaning_fee": 0.0,
        "service_fee": 0.0,
        "total_price_for_dates": 0.0,
        "total_price_display": "string",
        "currency": "USD",
        "fees_info": "string"
      },
      "availability": {
        "is_available_for_dates": false,
        "check_in": "string",
        "check_out": "string",
        "available_booking_dates": [
          "string"
        ]
      },
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      },
      "badges": [
        "string"
      ],
      "thumbnail_url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Vrbo Pricing & Availability",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Vrbo Property Details

Extract Vrbo rental property details, amenities, host badge, house rules, and room configurations.

- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/vrbo-details/
- Documentation: https://dataguru.cc/documentation/vrbo-details/

The examples find the `target` with [Vrbo Vacation Rentals Search](#vrbo-vacation-rentals-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Vrbo property URL or property ID |

**Response fields:** `property_id`, `url`, `listing_metadata`, `property_attributes`, `rating_metrics`, `location`, `photos`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/vrbo/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "property_id": "1234567890",
  "url": "https://example.com/...",
  "listing_metadata": {
    "listing_id": "1234567890",
    "title": "string",
    "room_type": "string",
    "host_name": "string",
    "superhost_status": false,
    "host_response_rate_pct": 0.0,
    "cancellation_policy_type": "string",
    "languages_spoken": [
      "string"
    ],
    "host_profile_image": "string"
  },
  "property_attributes": {
    "max_guest_capacity": 0,
    "bedroom_count": 0,
    "bed_count": 0,
    "bathroom_count": 0.0,
    "sleeping_arrangements": "string",
    "amenity_checklist": {
      "wifi": false,
      "pool": false,
      "kitchen": false,
      "hot_tub": false,
      "ev_charger": false,
      "ac": false,
      "parking": false,
      "pet_friendly": false
    },
    "all_amenities": [
      "string"
    ],
    "house_rules": [
      "string"
    ]
  },
  "rating_metrics": {
    "overall_rating": 0.0,
    "max_rating": 10.0,
    "rating_label": "string",
    "total_reviews": 0
  },
  "location": {
    "display_location": "string",
    "neighborhood_overview": "string",
    "latitude": 0.0,
    "longitude": 0.0,
    "nearby_places": [
      {
        "name": "string",
        "distance": "string",
        "more_info": "string"
      }
    ]
  },
  "photos": [
    "https://example.com/..."
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Vrbo Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
