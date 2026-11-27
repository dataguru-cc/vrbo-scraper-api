"""Vrbo scraper API: DataGuru Python SDK example.

Runs DataGuru's Vrbo APIs and prints the JSON they return:
  - Vrbo Vacation Rentals Search: $0.0012 per successful request ($1.20 per 1,000)
  - Vrbo Pricing & Availability: $0.0022 per successful request ($2.20 per 1,000)
  - Vrbo Property Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py vrbo-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def vrbo_search(dg):
    """Vrbo Vacation Rentals Search: Search vacation rentals, beach houses, and cabins on Vrbo with pricing and photos."""
    return dg.call(
        "vrbo-search",
        destination="Miami",
    )


def vrbo_pricing_availability(dg):
    """Vrbo Pricing & Availability. Finds a URL with Vrbo Vacation Rentals Search first (both calls are billed)."""
    results = vrbo_search(dg)
    url = first_url(results, r"https://www\.vrbo\.com/\d+")
    return dg.call("vrbo-pricing-availability", target=url)


def vrbo_details(dg):
    """Vrbo Property Details. Finds a URL with Vrbo Vacation Rentals Search first (both calls are billed)."""
    results = vrbo_search(dg)
    url = first_url(results, r"https://www\.vrbo\.com/\d+")
    return dg.call("vrbo-details", target=url)


EXAMPLES = {
    "vrbo-search": vrbo_search,
    "vrbo-pricing-availability": vrbo_pricing_availability,
    "vrbo-details": vrbo_details,
}
DEFAULT = ['vrbo-search', 'vrbo-pricing-availability', 'vrbo-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
