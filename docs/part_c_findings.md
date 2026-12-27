# Part C recommendation

Recommend Biryani, South Indian and Mughlai as the base-score shortlist. Use a limited pilot rather than a blanket rollout.

| Cuisine | Mean orders | Mean rating | Restaurants | Score |
|---|---:|---:|---:|---:|
| Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Biryani is stable across all four weight sets. South Indian and Mughlai are not: South Indian appears in the demand alternative, while Mughlai appears in the headroom alternative. Treat both as conditional picks and validate local demand and catalog gaps before expanding. The quality alternative instead includes Desserts and Bakery alongside Biryani.

The third-to-fourth gap is 0.2326 − 0.2063 = 0.0263 (Mughlai versus Desserts); this narrow gap makes the third pick sensitive to the scoring assumptions.

The score is an association-based prioritisation, not evidence that adding listings causes incremental orders (cause unknown). The data is a single monthly snapshot and cannot establish seasonality, future demand or cannibalisation.

Sources: outputs/part_b_cuisine_table.csv, outputs/part_c_scores.csv and outputs/part_c_results.txt.
