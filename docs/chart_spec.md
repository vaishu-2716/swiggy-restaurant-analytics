# Chart specification

## 1. Total orders by cuisine

Question: where is total volume concentrated? Use a horizontal bar chart because it compares categories. Y: cuisine; X: total monthly orders (orders). Start at zero so bar lengths represent true magnitudes; truncation would exaggerate differences. Use a single blue hue, with an accessible darker highlight for the selected cuisine; labels carry the meaning.

Source: outputs/part_b_cuisine_table.csv.

| Cuisine | Total orders |
|---|---:|
| North Indian | 97609 |
| Fast Food | 72194 |
| Biryani | 68481 |
| South Indian | 53990 |
| Chinese | 53622 |
| Pizza | 32215 |
| Mughlai | 24917 |
| Desserts | 21060 |
| Street Food | 20337 |
| Bakery | 16951 |
| Continental | 10464 |
| Healthy Bowls | 8415 |

## 2. Price-tier demand

Question: which price tier has the highest mean orders per listing? Use a bar chart for comparison. X: price tier; Y: mean monthly orders per restaurant (orders). Start Y at zero to avoid exaggerating differences in bar lengths. Use a colour-blind-friendly sequential blue scale with darker saturation for higher means, plus value labels.

Source: outputs/part_b_tier_table.csv.

| Price tier | Mean orders |
|---|---:|
| Mid | 433.1409 |
| Budget | 361.4941 |
| Premium | 325.3695 |
| Luxe | 172.4222 |

## 3. Investment score ranking

Question: which cuisines lead the base score and how close are the alternatives? Use a diverging horizontal bar chart for comparison, ordered by score. Y: cuisine; X: dimensionless score. Use zero as the common baseline, with negative scores extending left; truncating the axis would exaggerate differences. Use colour-blind-friendly blue for positive and orange for negative values, with labels and signs; use saturation for magnitude, not a rainbow.

Source: outputs/part_c_scores.csv.

| Cuisine | Score |
|---|---:|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Dashboard layout

Use a tiled layout with the total-orders and score rankings side by side and the price-tier chart below. Selecting a cuisine in the total-orders chart highlights that cuisine in the score ranking and filters the price-tier view to that cuisine. The displayed tier table above is the unfiltered view; filtered values would require recomputing from the cleaned listings. Provide a clear reset filter. Keep the investment scores fixed to the full twelve-cuisine comparison, rather than re-standardising on selection.
