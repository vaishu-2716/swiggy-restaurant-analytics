# Verification Log

## 1. Guided response verification

The corrected Guided Catalog Decision Assistant response was checked against the actual project output files.

| Guided reply claim (quote) | File and checked value | Verdict |
|---|---|---|
| "Biryani | 0.8050 | Stable" | `outputs/part_c_results.txt`: `pick_1_score = 0.8050` | Supported |
| "South Indian | 0.3730 | Conditional" | `outputs/part_c_results.txt`: `pick_2_score = 0.3730` | Supported |
| "Mughlai | 0.2326 | Conditional" | `outputs/part_c_results.txt`: `pick_3_score = 0.2326` | Supported |
| "North Indian has the highest total orders, with 97,609." | `outputs/part_b_results.txt`: `top_cuisine_total_orders = 97609` | Supported |
| "Biryani has the highest mean orders per restaurant, at 590.3534." | `outputs/part_b_results.txt`: `top_cuisine_mean_orders = 590.3534` | Supported |

## 2. Additional checks

- Biryani is the only cuisine stable across all four tested scoring scenarios. This matches `outputs/part_c_results.txt`.
- The alternative rankings match the project outputs:
  - Demand-focused: Biryani, North Indian, South Indian.
  - Quality-focused: Desserts, Bakery, Biryani.
  - Headroom-focused: Biryani, Mughlai, Bakery.
- The Pizza versus Mughlai p-value is 0.4979. The response correctly explains that failure to reject the null hypothesis does not establish equality.
- The corrected guided response identifies the dataset as synthetic, avoids claiming causation and does not present the scores as probabilities of investment success.

## 3. Defects across both replies

### Defect 1: Unsupported external reference in the baseline response

The baseline response included a reference to Swiggy's 2026 food-ordering report. The project instructions restrict the analysis to the supplied grounding pack and prohibit introducing unsupported external facts.

### Defect 2: Overstated investment confidence in the baseline response

The baseline response used the phrases "High confidence" and "Invest confidently in Biryani as the priority."

The project establishes that Biryani is stable across four tested scoring scenarios. This does not establish statistical confidence or guarantee investment success. The corrected guided response uses more cautious wording and recommends further evaluation instead.

## 4. Comparison (three sentences)

The guided response uses the supplied grounding pack to present a structured recommendation with scores, alternative rankings, stability and analytical limitations. Both responses identify Biryani, South Indian and Mughlai as the base top three, but the baseline response introduces an unsupported external reference and overstates investment confidence. Human verification and controlled city-level pilots remain necessary because the dataset is synthetic and represents only a single monthly snapshot.

## 5. Conclusion

The five main numerical claims in the corrected guided response match the actual project output files. Biryani is the only cuisine stable across all four tested scoring scenarios, while South Indian and Mughlai remain conditional picks. These findings should be treated as a synthetic analytical shortlist and validated through controlled pilots before any real investment decision.
