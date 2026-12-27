# Grounding pack

All data is synthetic and represents one monthly snapshot, not actual Swiggy operations.

## Grounding data

- Tier-1 listings: 1257 (`outputs/part_a_results.txt`, `tier1_rows`).
- Tier-1 monthly orders: 480255 (`outputs/part_a_results.txt`, `total_monthly_orders`).
- Mean orders per listing: 382.0644 (`outputs/part_a_results.txt`, `mean_monthly_orders`).
- Mean cleaned rating: 4.0872 (`outputs/part_a_results.txt`, `mean_rating_clean`).
- North Indian leads total orders with 97609 (`outputs/part_b_results.txt`, `top_cuisine_total_orders`).
- Biryani leads mean orders with 590.3534 (`outputs/part_b_results.txt`, `top_cuisine_mean_orders`).
- Mid leads price tiers by mean orders at 433.1409; Premium averages 325.3695 (`outputs/part_b_results.txt`, `mean_orders_Mid` and `mean_orders_Premium`).
- Test 1 rejects H0 at alpha 0.05; p rounds to 0.0000 (`outputs/part_b_results.txt`, `test1_p_one_tail` and `test1_reject_h0`).
- Pizza versus Mughlai: p = 0.4979, do not reject H0 (`outputs/part_b_results.txt`, `test2_p_one_tail` and `test2_reject_h0`).
- Base picks: Biryani 0.8050, South Indian 0.3730, Mughlai 0.2326 (`outputs/part_c_results.txt`, `pick_1` through `pick_3` and scores).
- Only Biryani is stable in all four weight sets (`outputs/part_c_results.txt`, `stable_in_all_four`).
- Alternative top threes:
  - Demand: Biryani; North Indian; South Indian.
  - Quality: Desserts; Bakery; Biryani.
  - Headroom: Biryani; Mughlai; Bakery.
  (`outputs/part_c_results.txt`, `top3_demand`, `top3_quality`, `top3_headroom`).
- Desserts ranks fourth at 0.2063 (`outputs/part_c_scores.csv`).

## Decision guidelines

1. Read the base ranking using 0.50 z_mean_orders + 0.30 z_mean_rating − 0.20 z_restaurants; the negative sign rewards headroom.
2. Stable means present in the base top three and every alternative top three; otherwise treat the pick as conditional.
3. Use orders per restaurant, rating and listing count together, not total orders alone.
4. Reject a one-tailed null only if p < 0.05; non-rejection does not establish equality or the reverse claim.
5. Treat patterns as associations, not proof that adding restaurants will increase orders.
