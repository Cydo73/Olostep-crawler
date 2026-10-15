"""Pilot step 3: find out what retrieving ONE page's Markdown costs.

Setup: pip install requests (already done)
Key: read from the OLOSTEP_API_KEY environment variable, as before.

Before running, note the credits on your Olostep dashboard.
This script retrieves exactly one page from the crawl you already ran
(crawl_ouydbbatzc). After running, note the credits again.
"""
import json
import os
import sys

import requests

KEY = os.environ.get("OLOSTEP_API_KEY")
if not KEY:
    sys.exit("Set the OLOSTEP_API_KEY environment variable first.")

URL = "https://api.olostep.com/v1/retrieve"
HEAD = {"Authorization": f"Bearer {KEY}"}
RETRIEVE_ID = "fe0c2yjsow"  # the index.html page from the second crawl

# Try the simplest form of the request first.
r = requests.get(URL, headers=HEAD, params={"retrieve_id": RETRIEVE_ID, "formats": "markdown"})
print("Attempt 1 status:", r.status_code)

if r.status_code != 200:
    print("Attempt 1 response:", r.text[:600])
    # Second form, only tried if the first was refused.
    r = requests.get(URL, headers=HEAD, params={"retrieve_id": RETRIEVE_ID, "formats": '["markdown"]'})
    print("Attempt 2 status:", r.status_code)

try:
    data = r.json()
except ValueError:
    print(r.text[:1000])
    sys.exit()

# Show the shape of the answer, with the long text cut short.
def trim(value):
    if isinstance(value, str) and len(value) > 300:
        return value[:300] + " ...[cut]"
    if isinstance(value, dict):
        return {k: trim(v) for k, v in value.items()}
    if isinstance(value, list):
        return [trim(v) for v in value]
    return value

print(json.dumps(trim(data), indent=2))
print("\nNow check your dashboard credits and send me this output and the new number.")
