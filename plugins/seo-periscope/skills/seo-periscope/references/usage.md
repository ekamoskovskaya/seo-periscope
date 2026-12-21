# Page snapshots

Run these commands from the folder containing SKILL.md with Python 3.10 or later. No additional packages are needed. On Windows, use 'py -3' if needed. Replace uppercase placeholders with approved values. Pass arguments separately and never paste untrusted text into a shell.

## Compare

    python3 scripts/collect.py --url "OWN_URL" --url "RIVAL_URL" --query "QUERY"

Repeat --url for each page. For a saved copy, use --html "URL" "PATH_TO_FILE" instead. A run with only local copies stays offline. To try the demo, use python3 scripts/collect.py --demo.

The JSON field 'exact' counts case-insensitive exact matches in the body including navigation. The 'schema' field describes JSON-LD presence and itemtype values. It does not validate markup. Ask for rendered HTML if JavaScript changes the content.

The collector reads selected public pages, robots.txt and permitted redirects. Use separate search evidence for rankings and separate data sources for traffic and backlinks. If a page is unavailable, state the limitation and use the remaining evidence.

## Repeat a check

    python3 scripts/collect.py --url "RIVAL_URL" --history "PRIVATE_FOLDER"

Use a private folder outside the repository. This stores the last successful observation per URL and source type. Repeat the command with the same folder and URL. The date you check a file does not establish its publication date. A null value for 'changes' means baseline. An empty object means the measured fields did not change. Dynamic HTML may affect hashes. Save dated outputs separately for a longer timeline.

Only at the user’s request, add --every 7d for weekly checks of live URLs or --every 12h for twice daily checks. The command starts immediately and runs until the process stops (Ctrl+C). For a specific time, schedule the one-off command separately. The script does not deliver messages, perform AI analysis or start a background job.

## Validate comparison inputs before collection

For a single search query, pass this example on standard input to python3 scripts/scope.py.

    {"own":"own.example","competitors":["a.example","b.example"],"query":"flowers","engine":["Google","Bing"],"region":["London","Liverpool"]}

For explicit pairs replace engine and region with `"pairs":[{"engine":"Google","region":"London"},{"engine":"Bing","region":"Liverpool"}]`. Use only the validated sites and pairs. Stop on invalid input. Ranks require separate evidence.

### Offline data format

Run `python3 scripts/scope.py < brief.json` to validate the selection. Run `python3 scripts/strategy.py brief.json observations.csv` for the evidence tables. The agent maps columns from the original exports to a separate UTF-8 CSV and preserves source file and row identifiers. Do not invent missing fields or infer rank from order in an unverified list.

```json
{"own":"own.example","competitors":["rival.example"],"scope":"site","channels":["all"]}
```

- `scope` accepts query, cluster, section or site. Use `query` for one term, `queries` for a list or `topic` for a section or named cluster. Use `channels` with organic, ai_search, ai or all. Optional `platforms` selects AI assistants. For search use `engine`, `region` or explicit `pairs` of engine and region. Restrict records to the agreed scope and dates before import.
- Required columns are kind, date (YYYY-MM-DD), domain and value. Include source (file and row), url and optionally status (ok or error). Set engine, region, device and query for search. Keep dimensions constant within a comparison. Split languages, models and modes with language, model and mode columns. Never merge different runs of one search export into one cell.
- rank uses an exact position or >N for a verified cutoff. Keep the best organic URL per domain per query and snapshot. A legacy rank CSV with position and type=organic also works. feature uses feature name and 1 or 0 for observed presence. visibility uses percent from 0 to 100 with method (provider and formula) and panel (fixed query set and weights) instead of query. Never compare across different panels or formulas.
- ai_search records a search AI block. ai records a standalone response with platform and exact question in query. For each, include a run ID and one row per selected host per response. Use mention, citation, recommendation and first joined by | when observed together. first means first ranked recommendation. Use none for a valid answer with no role. Use no_block for a confirmed absent search block on every domain. Omit failed checks from rates and flag them. Keep one ID per answer across brands. Match by actual brand and source, not a string fragment.
- change uses date, domain, source, action and optional topic instead of value. It records an observation, never its cause. Compare dates on matching panels. For rank coverage, use the same checked queries and depth for both sides. Pairwise counts can have different denominators. Do not pool them or average across channels. Cite underlying records and report unmatched and excluded rows.

## Two supplied captures

Run python3 scripts/captures.py "URL1" "URL2" for two direct links to dated copies of the same URL. Check missing and dates. A null changes field means insufficient copies.
