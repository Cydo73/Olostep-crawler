Methodology: how well does Olostep's crawl turn documentation sites into usable Markdown?
This document explains what I tested, how I measured it, and where the test is weak. Every metric is defined before any result is discussed, so the numbers can be checked and repeated.
Status: version 2, rewritten on 15 October 2026 to match the script (`run_test.py`) and the runs I actually made. The first runs were on 11 October 2026. I reran vLLM, Fabric and Snyk on 15 October 2026, after Olostep said the issues on those three sites should be fixed. I have not yet hand checked a fixed sample of pages, so read the percentages as indicative (see section 9).
1. The question
AI agents and retrieval pipelines read documentation as Markdown. If a crawl drops pages, flattens tables or loses code blocks, the model reads a damaged copy of the docs.
The question: when Olostep crawls a real documentation site, how much of the content survives as usable Markdown?
2. What was tested
Five documentation sites, each built with a different tool. For the large sites I tested one section only, so the test stays small enough to repeat.
#	Site	Built with	Start address	Pages in scope
1	Lugha API docs (my own)	Sphinx, Furo theme, 7 language builds	cydo73.github.io/lugha-api-docs/index.html	56 (8 pages in each of 7 languages)
2	Fabric	Sphinx on Read the Docs	docs.fabfile.org/en/latest/index.html	19
3	Slack developer docs	Docusaurus	docs.slack.dev/reference/block-kit	81
4	vLLM	MkDocs Material	docs.vllm.ai/en/latest/features	63
5	Snyk	GitBook	docs.snyk.io/developer-tools/snyk-cli/commands	41
Page counts come from each site's own sitemap or Sphinx search index, counted on 11 October 2026. The Lugha count assumes every language build matches the English one. For scale: Slack's sitemap has 3,250 pages in total, vLLM's has 2,855 (2,519 of them generated API reference), and Snyk's developer tools section has several hundred. In a full run the Lugha page limit is 60, which leaves a little room above 56.
Why these sites: they cover four documentation tools, a mix of prose, code and tables, and two sites (Slack and Snyk) that publish their own Markdown. I also included one site I wrote, so I know exactly what each page contains.
3. How a site was picked
A site had to be public, crawlable under its robots.txt, and have a sitemap or page list I could count. The per site record is in `olostep_site_register.xlsx`. Checks recorded on 11 October 2026:
Fabric (Read the Docs): robots.txt allows all crawling. Read the Docs asks automated visitors to identify themselves and stay under 4 requests per second.
Slack: robots.txt allows all crawling.
vLLM: robots.txt returns 404, so no crawl rules are published.
Snyk: robots.txt allows all crawling.
Lugha: my own site.
The terms pages for Slack, vLLM and Snyk are not yet recorded in the register. I will record them before treating this repository as final.
4. The answer key
A score only means something if there is a correct version to compare against. For every page the crawl returns, the answer key is the live HTML page at that address, fetched directly. I chose this because the five tools store their sources differently, but every one of them publishes HTML.
This means the test measures what Olostep kept from the rendered page. It does not measure Olostep against a site's own Markdown source.
What the script counts in the HTML, inside the main content container (the first match of `article`, `div[role=main]`, `div.document`, `div.body`, `main`, otherwise the whole body):
Code blocks: `<pre>` elements.
Tables: `<table>` elements.
Internal links: links to the same host, excluding the page itself, fragment links, mailto links and javascript links.
What the script counts in the Markdown:
Code blocks: fenced blocks (pairs of triple backtick lines) plus indented blocks (four spaces or a tab after a blank line, ignoring list items).
Tables: Markdown table separator lines.
Internal links: link targets, resolved against the page's final address after any redirect, keeping only the same host.
5. The metrics
Each metric is measured per page and summed per site.
Pages returned. The number of addresses the crawl listed. This can include raw source files, duplicate copies and query addresses.
Real distinct pages. Pages returned, minus raw source files (`/_sources/` addresses), duplicate `.md` copies and query addresses (any address containing `?`). Coverage is real distinct pages divided by pages in scope. This is a count, not a page by page match. The one exception is Fabric, where I matched page names against the search index.
Code blocks kept. For each page, the smaller of the HTML code count and the Markdown code count, summed over the site, divided by the summed HTML code count.
Tables kept. The same calculation for tables.
Links kept. The share of internal links in the HTML that also appear in the Markdown.
Cost and speed. Credits reported for each crawl, and seconds from start to finish.
Query addresses are skipped, not scored, and counted separately. Raw source files and duplicate copies are scored like any other page. They add nothing to the counts, because their HTML has no `<pre>`, `<table>` or links to find.
6. Procedure
Record the site, section, page count and robots.txt result in the register.
Send a POST to `/v1/crawls` with `start_url` set to the start address, `max_pages` set to the page limit, and `include_urls` set to the section path and `path/**`. Every other option stays at its default.
Poll the crawl until it is completed, then list its pages.
For each page, fetch the Markdown through `/v1/retrieve` with `formats=markdown`, and fetch the original HTML directly.
Save the raw Markdown and the HTML unchanged.
Run the scoring and save `pages.csv` and `summary.csv`.
Record the crawl date, the account tier, and the credits used.
My direct requests use the user agent `docs-fidelity-test/1.0 (github.com/Cydo073)` and pause 0.5 seconds between fetches, which keeps me well under the Read the Docs limit of 4 requests per second. I did not tune any settings to improve results. Default settings are what a first time user would get, apart from the include path and the page limit.
7. Run log
All runs used the free tier. Crawl IDs are included so Olostep can look up any run.
Date	Site	Crawl ID	Returned	Real distinct	Raw or duplicate	Query addresses	Code kept	Links kept	Credits	Seconds
11 Oct	Fabric	crawl_t5g4yxun56	19	13	6	0	31.2%	100%	19	120
11 Oct	Lugha	crawl_i0u2ao3kml	49	49	0	0	3.4%	100%	49	349
11 Oct	Slack	crawl_h8u6t55y63	81	81	0	0	80.2%	50.2%	81	470
11 Oct	vLLM	crawl_hh1hq74lso	1	1	0	0	none in sample	100%	1	28
11 Oct	Snyk	crawl_trmza4tv8n	41	36	5	0	100%, see note	88.0%	41	197
15 Oct	Fabric	crawl_aaft06qago	19	14	5	0	33.3%	100%	19	98
15 Oct	vLLM, run A	crawl_ywampox5wc	63	59	0	4	3.8%	96.0%	63	393
15 Oct	vLLM, run B	crawl_0h13jyn7sv	63	59	0	4	3.9%	85.8%	63	299
15 Oct	Snyk	crawl_2bj0mkk186	41	36	5	0	100%, see note	88.3%	41	196
Notes on the log:
The 11 October runs before these used a limit of 10 pages and are saved in `results_run1`. The full run above is saved in `results_full_11oct`. An earlier vLLM run with a limit of 10 returned 9 real pages and one query address. The 11 October vLLM row above is the full run with a limit of 63.
The Fabric 31.2% and 33.3% come from different crawls with different page sets. A separate rescoring of an earlier 10 page Fabric sample gave 36.7%, after I taught the script to count indented code blocks.
The page sets change between runs. The two vLLM runs share 56 of their 59 pages. The 15 October Fabric run shares 12 of its 14 real pages with 11 October. The two Snyk runs share 31 of 36, and together they cover all 41 pages in scope.
The Snyk code score rests on very few blocks. On 11 October the HTML held 2 `<pre>` blocks while the Markdown held 54 fenced blocks. GitBook does not mark most code the way the script looks for it, so the 100% is not a reliable measure of Snyk's code.
8. Rules I followed
I checked each site's robots.txt before crawling, as recorded in section 3.
My direct requests identify me and stay under the Read the Docs rate limit.
Slack and Snyk content is proprietary. I quote only short excerpts, always with a link to the source page.
Because that content is proprietary, the saved Slack and Snyk pages are not in this repository. Their page lists and scores are in the CSV files, and `python run_test.py --full` regenerates the pages.
My API key stays out of this repository. It is read from the `OLOSTEP_API_KEY` environment variable and is never saved in a file that gets committed.
9. Limits of this test
Five sites, with one section from each large site, is a small sample. It shows patterns, not rules.
One location (Kampala), one account tier, and two dates. Docs and crawlers change.
Default settings only. A tuned crawl might score differently.
The script measures structure, not readability. The Markdown also carries each page's navigation menu and footer, which can lift the link scores.
Coverage is a count. Except for Fabric, I have not matched the returned pages one by one against the sitemap lists.
Single runs can mislead, because the set of pages returned changes from run to run.
Code detection depends on `<pre>` elements in the HTML, which works for Sphinx and MkDocs Material and fails for GitBook. I have not fixed this, so Snyk's code structure score is not measured.
Checks on the script so far. My first scoring showed 0% of Fabric's code blocks kept, because the script did not count indented code. After fixing it, rescoring the same saved pages gave 36.7%. I also inspected one Lugha page by hand (`authentication.html`): the HTML has 3 `<pre>` blocks, and in the Markdown the same code appears as plain paragraphs with backslashes before underscores. Across the whole Lugha run on 11 October the HTML held 203 code blocks and the Markdown recovered 7, none fenced.
Added on 2 December 2026. I checked whether the text of the code survived, on the saved pages for vLLM (run B), Lugha and Fabric. See section 12.
Still not done. A fixed sample of pages, checked by hand across all five sites. Snyk's code counter is not fixed. The exclude path idea for raw files and copies is untested. Slack and Snyk were not checked for code text, because their pages were not saved. Until these are done, treat every percentage as a starting point.
10. Reproducing this
Setup:
```
pip install requests beautifulsoup4
```
Set `OLOSTEP_API_KEY` in the same window you run the script in. In PowerShell:
```
$env:OLOSTEP_API_KEY = "your key here"
```
Commands:
```
python run_test.py --dry-run
python run_test.py --full
python run_test.py --only vllm --start https://docs.vllm.ai/en/latest/features --pages 63
python run_test.py --rescore
python check_code_text.py results vllm
python check_code_text.py results_full_11oct lugha
python check_code_text.py results_full_11oct fabric
```
`--dry-run` shows the plan and the credit estimate and spends nothing. `--rescore` recomputes the scores from the saved files and spends no Olostep credits. `check_code_text.py` also reads saved files only. Each run writes to the `results` folder and replaces `pages.csv` and `summary.csv`, so copy the folder before you run again.
11. Changes since the last version
Version 1 was a draft with unfinished items. Version 2 is written to match the script and the runs.
The answer key is now described as the live HTML page of each returned address. Version 1 said source files and each site's own Markdown, which is not what the script does.
The Lugha scope is now the whole site in 7 language builds (56 pages), not the English build alone.
Added the run log, the 15 October reruns, the definition of real distinct pages, and the known problems with code counting on GitBook.
Version 3 (2 December 2026) adds the code text check in section 12, corrects how the low vLLM and Lugha code scores should be read, and states in the article which questions were tested and which were not.
12. The code text check (added 2 December 2026)
Why. The structure score asks if a block still looks like code in the Markdown. It does not ask if the words of the code are still there. A low structure score can therefore be read as lost code when it is not. This check asks the second question.
Method. `check_code_text.py` reads the saved files and spends no credits. For every `<pre>` block in the saved HTML it takes each line with at least 6 characters. It removes all backslashes and squeezes all whitespace in the line and in the Markdown. It also removes the empty anchor links that MkDocs Material puts on every code line, shaped like `[](...#__codelineno-0-3)`. A line counts as found if its text appears in the Markdown.
Results.
Site	Pages checked	Code blocks in HTML	Blocks with every line found	Lines found
vLLM, run B, 15 Oct	59	359	356 (99.2%)	3034 of 3079 (98.5%)
Lugha, 11 Oct	49	203	203 (100%)	1155 of 1155
Fabric, 11 Oct (includes raw source files)	19	32	32 (100%)	146 of 146
The three vLLM blocks that did not match are two Mermaid diagrams (`vllm_32`, `vllm_53`) and one Python example (`vllm_9`) that I did not look into.
What vLLM's Markdown looks like. Across run B the structure script recognised 14 of 359 blocks, all indented and none fenced. On the two pages I read line by line (reasoning outputs and interleaved thinking), each block is on one line inside backticks, with line breaks turned into spaces. The empty anchor links number 3,560 across the 59 pages and make up about 31% of all characters in the Markdown (291,178 of 946,024). Per page, the script recognised 1 of 40 blocks on multimodal_inputs, 9 of 10 on tool_calling and 0 of 18 on reasoning_outputs.
Limits of this check.
Only vLLM's run B was saved, so run A is not covered.
Slack and Snyk are not covered, because their pages were not saved. Snyk's HTML code count is also unreliable (section 9).
The match ignores line breaks, indentation and backslashes on purpose. It cannot show that code copied from the Markdown would run.
An earlier version of this check, which kept backslashes in the comparison, matched only 86.5% of vLLM lines and 64.9% of vLLM blocks in full. Every line that failed ended in a trailing backslash, and 380 source lines in the vLLM sample end that way. I did not work out whether the crawl changes those backslashes or my own matching does. This is an open question, and it matters for anyone who copies shell commands from the Markdown.
I did not test whether the flattening on vLLM comes from the crawl or from the theme's markup, and I did not test whether Lugha's Furo theme causes its escaping.
