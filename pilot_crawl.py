"""Pilot crawl: 5 pages of Fabric's docs through Olostep.

Purpose: find out how many credits a small crawl really uses, and what the
returned objects look like, before the real run.

Setup, in a terminal:
    pip install olostep
    set the key in your environment (do not type it into this file):
        PowerShell:  $env:OLOSTEP_API_KEY = "your key here"
        Mac or Linux: export OLOSTEP_API_KEY="your key here"
Run:
    python pilot_crawl.py
Before running, note the credits shown on your Olostep dashboard. After
running, note them again.
"""
import os
import sys
from pathlib import Path

from olostep import Olostep

key = os.environ.get("OLOSTEP_API_KEY")
if not key:
    sys.exit("Set the OLOSTEP_API_KEY environment variable first.")

client = Olostep(api_key=key)

crawl = client.crawls.create(
    start_url="https://docs.fabfile.org/en/latest/",
    max_pages=5,
    include_urls=["/en/latest/**"],
)
print("Crawl started:", crawl.id, crawl.status)

crawl.wait_till_done(check_every_n_secs=5)

# Raw crawl information. Look for a credits field in this output.
print("Crawl info:", crawl.info())

out = Path("pilot_output")
out.mkdir(exist_ok=True)

for i, page in enumerate(crawl.pages(), 1):
    print(i, page.url, page.retrieve_id)
    content = page.retrieve(["markdown"])
    # The exact attribute name is not confirmed, so show what is available.
    print("   retrieved type:", type(content).__name__)
    print("   attributes:", [a for a in dir(content) if not a.startswith("_")][:15])
    text = getattr(content, "markdown_content", None) or str(content)
    (out / f"page_{i}.md").write_text(text, encoding="utf-8")

print("Done. Saved files are in the pilot_output folder.")
