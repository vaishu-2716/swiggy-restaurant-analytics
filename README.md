# Swiggy Restaurant Catalog Decision Pack

Business Analytics with Gen & Agentic AI — synthetic data only. The decision is which cuisines to expand, balancing orders per listing, ratings and existing catalog size. All results describe the generated snapshot, not real Swiggy operations.

## Reproduce

Use Python 3.9 or newer (the pinned package versions below were used with Python 3.13; use a compatible Python version). From the repository root:

```sh
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The generator creates data/ locally; it is deliberately not committed. Part A writes the fingerprint, results and chain diagnostic. Part B rebuilds the cleaned table and writes results and three CSVs. Part C rebuilds the full-precision cuisine table in memory and writes scores and results. All scripts run from the root.

## Raw fingerprint

```
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Cleaning decisions

1. Exact duplicates are removed, keeping the first occurrence, because repeated identical listings would double-count orders.
2. Defects are counted before standardisation and replacement so the original quality problems remain auditable.
3. Text is normalised with the specified mappings so spelling variants do not split the same city or cuisine, and chain flags become comparable.
4. Impossible ratings, prices and orders are replaced by their respective valid-column medians to retain listings without letting invalid values distort aggregates; all three medians are computed on the de-duplicated all-city data before any replacement.
5. Blank ratings are retained and filled with the observed mean after impossible ratings are corrected, avoiding loss of otherwise valid listings; the mean is computed before filling.
6. Tier-2 cities are excluded because the decision concerns Tier-1 listings only.
7. Price tiers are assigned after cleaning to prevent erroneous prices from placing listings in the wrong tier.

## Navigation

- Part A: code/part_a.py, outputs/part_a_results.txt, docs/kpi_tree.md and docs/data_dictionary.md.
- Part B: code/part_b.py, outputs/part_b_results.txt and the three part_b CSVs, docs/part_b_findings.md.
- Part C: code/part_c.py, outputs/part_c_results.txt, outputs/part_c_scores.csv and docs/part_c_findings.md.
- Part D: agent/ and docs/chart_spec.md and docs/executive_memo.md. Complete the two actual chat runs and verification before submission.

## AI assistance

An AI assistant helped draft the cleaning, aggregation, testing and scoring scripts and the initial documentation. The generated code was executed to produce the committed outputs. The submitter should review and explain every line, and personally perform and verify the Part D chat runs before submission.
