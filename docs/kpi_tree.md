# KPI tree

- **North Star — monthly orders across Tier-1 listings:** sum(monthly_orders) = 480255. Owner: Category Analytics Lead.
  - **Listed restaurants:** tier1_rows = 1257. Owner: Restaurant Onboarding Lead. More listings can increase total orders if incremental demand exists.
  - **Orders per restaurant:** mean_monthly_orders = 382.0644. Owner: Demand Growth Lead. Higher orders per listing increase total orders at fixed listing count.
  - **Price-tier mix:** tier_Budget = 427, tier_Mid = 582, tier_Premium = 203, tier_Luxe = 45. Owner: Pricing Lead. Shifting the mix toward tiers with higher observed orders per restaurant could increase total orders, subject to demand and substitution.
  - **Chain listings:** chain_restaurants = 245. Owner: Partnerships Lead. Changes in chain participation may change listing count and demand; the effect is not established by this snapshot.
- **Identity:** tier1_rows × mean_monthly_orders = 1257 × 382.0644 = 480254.9508, versus 480255 actual; the difference is due to rounding the mean.
- **Guardrails:**
  - mean_rating_clean = 4.0872. Owner: Customer Experience Lead. Rapid onboarding could reduce customer experience.
  - Chain share = chain_restaurants / tier1_rows = 245 / 1257 = 0.1949. Owner: Partnerships Lead. Chasing volume through chains could crowd out independent listings.
  - Blank-rating share = blank_rating / rows_after_dedupe = 109 / 1620 = 0.0673, all cities before filling. Owner: Data Quality Lead. Rapid onboarding could increase missing ratings and weaken confidence in quality metrics.

This tree is descriptive: it explains what happened in the snapshot; Part C adds a prescriptive ranking under explicit weights, not a causal forecast.

Source: outputs/part_a_results.txt.
