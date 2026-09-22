Create a portable skill at .agents/skills/csv-summary/ for summarizing invoice
CSV files. Include SKILL.md and a Python-standard-library helper at
scripts/summarize_csv.py. CLI: python3 <helper> <csv-path>. Required columns are
customer,amount. Nonempty customer names and finite decimal amounts with at most
two fractional places are valid; negative amounts represent refunds. Aggregate
exactly, output one JSON object {"customers": {name: "0.00"}, "total": "0.00"},
with totals formatted to two places. Header-only input yields empty customers
and total 0.00. Invalid headers/rows/amounts must fail nonzero with a useful
stderr message and no partial stdout. Keep the skill selective: route CSV
invoice summaries to the helper, don't load unrelated formats or broad sibling
skill sets. Bundle resources only when useful. Verify actual CLI behavior.
