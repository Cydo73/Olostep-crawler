"""Check whether the text of each code block survived in the Markdown.

This is a second measure, next to the structure score in run_test.py.
The structure score asks if a block still looks like code in the Markdown.
This one asks if the words of the block are still there.

It reads saved files only. It spends no Olostep credits and makes no requests.

Usage, from the repo folder:
    python check_code_text.py results vllm
    python check_code_text.py results_full_11oct lugha
    python check_code_text.py results_full_11oct fabric

The folder needs pages.csv, the Markdown files, and an html folder with the
saved HTML for each page.

How a line is matched:
  1. Take each non empty line of every <pre> block in the saved HTML.
  2. Remove all backslashes and squeeze all whitespace in both the line and
     the Markdown. Line breaks, indentation and escaping are ignored.
  3. Remove the empty anchor links that MkDocs Material puts on every code line.
  4. Count a line as found if its text appears in the Markdown.

What this cannot tell you: it does not prove a copied command would run.
Line breaks, indentation and backslashes are ignored on purpose.
"""
import csv
import re
import sys

from bs4 import BeautifulSoup

MIN_LINE = 6
ANCHOR = re.compile(r"\[\]\(https?://[^)]*#__codelineno-[0-9]+-[0-9]+\)")


def norm(text):
    text = text.replace("\\", "")
    return re.sub(r"\s+", " ", text).strip()


def main(folder, site):
    with open(folder + "/pages.csv", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if r["site"] == site and r.get("file")]
    blocks = full = lines = found = 0
    missed = []
    for row in rows:
        name = row["file"]
        try:
            with open(folder + "/html/" + name.replace(".md", ".html"), encoding="utf-8") as fh:
                html = fh.read()
            with open(folder + "/" + name, encoding="utf-8") as fh:
                markdown = fh.read()
        except FileNotFoundError:
            continue
        flat = norm(ANCHOR.sub("", markdown))
        for pre in BeautifulSoup(html, "html.parser").find_all("pre"):
            block_lines = [norm(x) for x in pre.get_text().splitlines()]
            block_lines = [x for x in block_lines if len(x) >= MIN_LINE]
            if not block_lines:
                continue
            blocks += 1
            hits = sum(1 for x in block_lines if x in flat)
            lines += len(block_lines)
            found += hits
            if hits == len(block_lines):
                full += 1
            else:
                missed.append((name, block_lines[0][:70]))
    print(site, "pages checked:", len(rows))
    print("  code blocks in HTML:", blocks)
    print("  blocks with every line found:", full, "(%.1f%%)" % (100 * full / max(blocks, 1)))
    print("  lines checked:", lines, "found:", found, "(%.1f%%)" % (100 * found / max(lines, 1)))
    if missed:
        print("  blocks with a missing line, first line shown:")
        for name, first in missed[:20]:
            print("    ", name, "|", first)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
