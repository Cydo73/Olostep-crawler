"""Pilot step 2: find out what the first crawl really cost, and why it
returned only 1 page.

Setup: pip install requests
The key is read from the OLOSTEP_API_KEY environment variable, as before.
Run: python pilot2_diagnose.py

Part A reads the first crawl's details. It costs no credits.
Part B runs one new crawl of up to 5 pages, starting from index.html,
and does NOT fetch page content, so it shows the crawl cost on its own.
"""
import json
import os
import sys
import time

import requests

KEY = os.environ.get("OLOSTEP_API_KEY")
if not KEY:
    sys.exit("Set the OLOSTEP_API_KEY environment variable first.")

BASE = "https://api.olostep.com/v1"
HEAD = {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}


def show(title, response):
    print("\n" + title)
    print("HTTP status:", response.status_code)
    try:
        print(json.dumps(response.json(), indent=2)[:3000])
    except ValueError:
        print(response.text[:1000])


# Part A: details of the first crawl (no credits used)
first_id = "crawl_aqdik0qgb3"
show("PART A: first crawl details", requests.get(f"{BASE}/crawls/{first_id}", headers=HEAD))

# Part B: one new crawl, starting from the explicit index.html address
body = {
    "start_url": "https://docs.fabfile.org/en/latest/index.html",
    "max_pages": 5,
    "include_urls": ["/en/latest/**"],
}
r = requests.post(f"{BASE}/crawls", headers=HEAD, json=body)
show("PART B: new crawl started", r)
if r.status_code != 200:
    sys.exit("The new crawl did not start. Send me the output above.")

crawl_id = r.json()["id"]
for _ in range(60):
    info = requests.get(f"{BASE}/crawls/{crawl_id}", headers=HEAD).json()
    print("status:", info.get("status"), "pages:", info.get("pages_count"))
    if info.get("status") == "completed":
        break
    time.sleep(5)

show("PART B: final crawl details", requests.get(f"{BASE}/crawls/{crawl_id}", headers=HEAD))
show("PART B: pages found", requests.get(f"{BASE}/crawls/{crawl_id}/pages", headers=HEAD))
print("\nNow check your dashboard credits and send me everything printed above.")
