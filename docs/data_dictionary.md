# Raw data dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing identifier | Integer | Catalog Operations | Duplicate rows repeat the same ID; counting raw IDs without deduplication inflates listings. |
| restaurants_raw | restaurant_name | Listing name | Text | Catalog Operations | Names are not reliable unique identifiers. |
| restaurants_raw | city | Listing city | City name | Geographic Operations | Aliases, case and whitespace variants: 24 distinct raw spellings versus 12 standardised cities. |
| restaurants_raw | cuisine | Main cuisine | Cuisine name | Category Operations | Case, hyphens, spacing and Fastfood variants: 21 distinct raw spellings versus 12 standardised cuisines. |
| restaurants_raw | price_for_two | Typical price for two | INR | Pricing | Extra zero: 13 values above 3000 after deduplication. |
| restaurants_raw | rating | Average customer rating | 0–5 | Customer Experience | 109 blanks and 14 impossible values above 5 after deduplication. |
| restaurants_raw | rating_count | Number of ratings behind average | Count | Customer Experience | Ratings based on few reviews can be less reliable; the analysis uses unweighted restaurant ratings. |
| restaurants_raw | monthly_orders | Orders in one month | Count | Order Analytics | 13 negative values after deduplication. |
| restaurants_raw | is_chain | Chain membership | Yes/No, with raw variants | Partnerships | 89 de-duplicated rows are neither exactly Yes nor No; case and abbreviations require mapping. |

Counts: outputs/part_a_results.txt and outputs/chain_diagnostic.txt.
