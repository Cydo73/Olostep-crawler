"""Olostep docs crawl fidelity test: one script, one run.

For each site: crawl with Olostep, fetch each page's Markdown, fetch the
original page HTML, and compare structure (code blocks, tables, links).

Setup:
    pip install requests beautifulsoup4
    set OLOSTEP_API_KEY in your environment (same window you run this in)

Usage:
    python run_test.py --dry-run          shows the plan and the credit estimate, spends nothing
    python run_test.py                    runs all sites
    python run_test.py --only fabric      runs one site
    python run_test.py --pages 5          overrides the page cap for every site
    python run_test.py --full             uses the full scope for each site
    python run_test.py --only slack --start ADDRESS   tries another start address
    python run_test.py --rescore          recomputes the scores from the files already saved in
                                          the results folder. It spends no Olostep credits.

Outputs go to the results folder: raw Markdown per page, saved HTML per page,
pages.csv and summary.csv (rescoring writes pages_rescored.csv and summary_rescored.csv).
"""
import argparse
import csv
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

# Settings you may change

# Measured on 2026-10-11: a full run spent exactly the crawl credits, so
# retrieving the Markdown of a crawled page did not use extra credits.
ESTIMATED_RETRIEVE_CREDITS = 0
CREDIT_LIMIT = 400          # the script stops before going past this estimate
DEFAULT_CAP = 10            # pages per site
PAUSE_SECONDS = 0.5         # pause between direct page fetches
USER_AGENT = "docs-fidelity-test/1.0 (github.com/Cydo73)"

SITES = [
    {"name": "fabric", "tool": "Sphinx on Read the Docs",
     "start": "https://docs.fabfile.org/en/latest/index.html", "path": "/en/latest"},
    {"name": "lugha", "tool": "Sphinx",
     "start": "https://cydo73.github.io/lugha-api-docs/index.html", "path": "/lugha-api-docs"},
    {"name": "slack", "tool": "Docusaurus",
     "start": "https://docs.slack.dev/reference/block-kit", "path": "/reference/block-kit"},
    {"name": "vllm", "tool": "MkDocs Material",
     "start": "https://docs.vllm.ai/en/latest/features/", "path": "/en/latest/features"},
    {"name": "snyk", "tool": "GitBook",
     "start": "https://docs.snyk.io/developer-tools/snyk-cli/commands",
     "path": "/developer-tools/snyk-cli/commands"},
]

# Pages per site for a full run (from the sitemap and search index counts).
# Lugha is 7 language builds of about 8 pages each, so 60 leaves a little room.
SCOPE = {"fabric": 19, "lugha": 60, "slack": 81, "vllm": 63, "snyk": 41}

BASE = "https://api.olostep.com/v1"
OUT = Path("results")


# Metric helpers

# The most specific content container first. A broad container such as main can
# include the whole sidebar menu, which would inflate the link counts.
MAIN_SELECTORS = ["article", "div[role=main]", "div.document", "div.body", "main"]


def main_html(soup):
    for sel in MAIN_SELECTORS:
        found = soup.select_one(sel)
        if found:
            return found
    return soup.body or soup


def norm(url):
    url = url.split("#")[0]
    return url[:-1] if url.endswith("/") else url


def html_facts(html, page_url):
    soup = BeautifulSoup(html, "html.parser")
    area = main_html(soup)
    host = urlparse(page_url).netloc
    links = set()
    for a in area.find_all("a", href=True):
        href = a["href"]
        if href.startswith(("#", "mailto:", "javascript:")):
            continue
        full = urljoin(page_url, href)
        if urlparse(full).netloc == host and norm(full) != norm(page_url):
            links.add(norm(full))
    return {"code": len(area.find_all("pre")), "tables": len(area.find_all("table")), "links": links}


TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
MD_LINK = re.compile(r"\]\(([^)\s]+)")
LIST_ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s")


def indented_code_blocks(lines):
    """Count runs of lines indented by 4 spaces or a tab after a blank line."""
    count, in_fence, in_block, prev_blank = 0, False, False, True
    for ln in lines:
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
            in_block = False
            prev_blank = False
            continue
        if in_fence:
            continue
        blank = not ln.strip()
        indented = ln.startswith(("    ", "\t")) and not LIST_ITEM.match(ln)
        if indented and (prev_blank or in_block):
            if not in_block:
                count += 1
            in_block = True
        elif not blank:
            in_block = False
        prev_blank = blank
    return count


def md_facts(markdown, page_url):
    lines = markdown.splitlines()
    fenced = sum(1 for ln in lines if ln.lstrip().startswith("```")) // 2
    indented = indented_code_blocks(lines)
    tables = sum(1 for ln in lines if TABLE_SEP.match(ln))
    host = urlparse(page_url).netloc
    links = set()
    for target in MD_LINK.findall(markdown):
        if target.startswith(("#", "mailto:")):
            continue
        full = urljoin(page_url, target)
        if urlparse(full).netloc == host and norm(full) != norm(page_url):
            links.add(norm(full))
    return {"code": fenced + indented, "fenced": fenced, "indented": indented,
            "tables": tables, "links": links}


# Olostep calls

def headers(key):
    return {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}


def crawl_site(key, site, cap):
    path = site["path"]
    body = {"start_url": site["start"], "max_pages": cap,
            "include_urls": [path, path + "/**"]}
    r = requests.post(f"{BASE}/crawls", headers=headers(key), json=body, timeout=60)
    r.raise_for_status()
    crawl_id = r.json()["id"]
    info = {}
    for _ in range(120):
        info = requests.get(f"{BASE}/crawls/{crawl_id}", headers=headers(key), timeout=60).json()
        if info.get("status") == "completed":
            break
        time.sleep(5)
    pages = requests.get(f"{BASE}/crawls/{crawl_id}/pages", headers=headers(key), timeout=60).json()
    return crawl_id, info, pages.get("pages", [])


def retrieve_markdown(key, retrieve_id):
    r = requests.get(f"{BASE}/retrieve", headers={"Authorization": f"Bearer {key}"},
                     params={"retrieve_id": retrieve_id, "formats": "markdown"}, timeout=120)
    r.raise_for_status()
    data = r.json()
    if data.get("markdown_content"):
        return data["markdown_content"]
    hosted = data.get("markdown_hosted_url")
    if hosted:
        return requests.get(hosted, timeout=120).text
    return ""


def fetch_html(url):
    time.sleep(PAUSE_SECONDS)
    r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=60)
    r.raise_for_status()
    return r.text, r.url   # r.url is the final address after any redirect


# Scoring shared by the live run and the rescore

def pct(a, b):
    return "" if b == 0 else round(100 * a / b, 1)


class Tally:
    def __init__(self):
        self.code_f = self.code_e = self.tab_f = self.tab_e = self.link_f = self.link_e = 0
        self.rows = []

    def add(self, site, i, url, md, html, base=None):
        base = base or url   # the final address after redirects, used to resolve links
        h, m = html_facts(html, base), md_facts(md, base)
        self.code_e += h["code"]; self.code_f += min(m["code"], h["code"])
        self.tab_e += h["tables"]; self.tab_f += min(m["tables"], h["tables"])
        self.link_e += len(h["links"]); self.link_f += len(h["links"] & m["links"])
        self.rows.append({
            "site": site, "file": f"{site}_{i}.md", "url": url, "ok": bool(md.strip()),
            "md_chars": len(md),
            "html_code": h["code"], "md_code": m["code"],
            "md_code_fenced": m["fenced"], "md_code_indented": m["indented"],
            "html_tables": h["tables"], "md_tables": m["tables"],
            "html_links": len(h["links"]), "links_kept": len(h["links"] & m["links"]), "note": "",
        })

    def summary_fields(self):
        return {"code_blocks_kept_pct": pct(self.code_f, self.code_e),
                "tables_kept_pct": pct(self.tab_f, self.tab_e),
                "links_kept_pct": pct(self.link_f, self.link_e)}


def write_csv(path, rows):
    if not rows:
        return
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def is_junk(url):
    return "?" in url


# Rescore from saved files, no Olostep calls

def rescore(only):
    pages_path, summary_path = OUT / "pages.csv", OUT / "summary.csv"
    if not pages_path.exists() or not summary_path.exists():
        sys.exit("results/pages.csv and results/summary.csv are needed for --rescore.")
    with open(pages_path, encoding="utf-8") as fh:
        old_pages = list(csv.DictReader(fh))
    with open(summary_path, encoding="utf-8") as fh:
        old_summary = {r["site"]: r for r in csv.DictReader(fh)}
    (OUT / "html").mkdir(exist_ok=True)
    all_rows, summary = [], []
    for site in [s for s in SITES if not only or s["name"] == only]:
        name = site["name"]
        rows = [r for r in old_pages if r["site"] == name]
        tally, junk = Tally(), 0
        print(f"\n== {name} ==")
        for i, row in enumerate(rows, 1):
            url, md_file = row["url"], OUT / f"{name}_{i}.md"
            if is_junk(url):
                junk += 1
                print(f"  {i}. skipped, query address: {url}")
                continue
            if not md_file.exists():
                continue
            try:
                html, final_url = fetch_html(url)
            except Exception as exc:
                print("  failed:", url, exc)
                continue
            (OUT / "html" / f"{name}_{i}.html").write_text(html, encoding="utf-8")
            tally.add(name, i, url, md_file.read_text(encoding="utf-8"), html, final_url)
            print(f"  {i}. {url}")
        old = old_summary.get(name, {})
        summary.append({"site": name, "tool": site["tool"],
                        "pages_returned": old.get("pages_returned", ""),
                        "junk_query_urls": junk,
                        "coverage_vs_cap_pct": old.get("coverage_vs_cap_pct", ""),
                        **tally.summary_fields(),
                        "crawl_credits": old.get("crawl_credits", "")})
        all_rows += tally.rows
    write_csv(OUT / "pages_rescored.csv", all_rows)
    write_csv(OUT / "summary_rescored.csv", summary)
    print("\nSummary")
    print(json.dumps(summary, indent=2))


# Main run

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--rescore", action="store_true")
    ap.add_argument("--only")
    ap.add_argument("--pages", type=int, default=DEFAULT_CAP)
    ap.add_argument("--full", action="store_true", help="use the full scope for each site")
    ap.add_argument("--start", help="override the start address (use with --only)")
    args = ap.parse_args()

    if args.rescore:
        rescore(args.only)
        return

    sites = [dict(s) for s in SITES if not args.only or s["name"] == args.only]
    if args.start and len(sites) == 1:
        sites[0]["start"] = args.start

    def cap_for(site):
        return SCOPE[site["name"]] if args.full else args.pages

    per_page = 1 + ESTIMATED_RETRIEVE_CREDITS
    planned = sum(cap_for(s) for s in sites) * per_page
    print(f"Plan: {len(sites)} sites, about {per_page} credit per page.")
    print(f"Estimated worst case: {planned} credits. Limit set to {CREDIT_LIMIT}.")
    if args.dry_run:
        for s in sites:
            print(" ", s["name"], cap_for(s), "pages,", s["start"])
        return
    if planned > CREDIT_LIMIT:
        sys.exit("The plan is over the credit limit. Lower --pages or raise CREDIT_LIMIT.")

    key = os.environ.get("OLOSTEP_API_KEY")
    if not key:
        sys.exit("Set the OLOSTEP_API_KEY environment variable first.")

    OUT.mkdir(exist_ok=True)
    (OUT / "html").mkdir(exist_ok=True)
    spent = 0
    page_rows, summary_rows = [], []

    for site in sites:
        name = site["name"]
        print(f"\n== {name} ==")
        started = time.time()
        cap = cap_for(site)
        crawl_id, info, pages = crawl_site(key, site, cap)
        crawl_credits = info.get("credits_consumed") or len(pages)
        spent += crawl_credits
        print(f"crawl {crawl_id}: {len(pages)} pages, {crawl_credits} credits")

        tally, junk = Tally(), 0
        for i, page in enumerate(pages, 1):
            url = page["url"]
            if is_junk(url):
                junk += 1
                page_rows.append({"site": name, "file": "", "url": url, "ok": False,
                                  "note": "query address, skipped"})
                print(f"  {i}. skipped, query address: {url}")
                continue
            try:
                md = retrieve_markdown(key, page["retrieve_id"])
                spent += ESTIMATED_RETRIEVE_CREDITS
                html, final_url = fetch_html(url)
            except Exception as exc:
                print("  failed:", url, exc)
                page_rows.append({"site": name, "file": "", "url": url, "ok": False,
                                  "note": str(exc)[:120]})
                continue
            (OUT / f"{name}_{i}.md").write_text(md, encoding="utf-8")
            (OUT / "html" / f"{name}_{i}.html").write_text(html, encoding="utf-8")
            tally.add(name, i, url, md, html, final_url)
            print(f"  {i}. {url}")
        page_rows += tally.rows

        summary_rows.append({
            "site": name, "tool": site["tool"], "page_cap": cap,
            "pages_returned": len(pages), "junk_query_urls": junk,
            "coverage_vs_cap_pct": pct(len(pages), cap),
            **tally.summary_fields(),
            "crawl_credits": crawl_credits, "seconds": round(time.time() - started),
        })

    write_csv(OUT / "pages.csv", page_rows)
    write_csv(OUT / "summary.csv", summary_rows)
    print("\nSummary")
    print(json.dumps(summary_rows, indent=2))
    print(f"\nCredits spent by crawls: {spent}. Check your dashboard for the real number.")


if __name__ == "__main__":
    main()
