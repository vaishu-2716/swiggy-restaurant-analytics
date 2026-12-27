# Part B findings

North Indian leads total orders with 97609, whereas Biryani leads mean orders per restaurant at 590.3534. Total orders combine listing count and demand per listing, so the leaders need not be the same.

Mid leads price tiers by mean orders (433.1409); Biryani | Mid is the best eligible cell (627.2469 mean orders). This comparison is per restaurant, not a claim about revenue.

Test 1: H0: mean Premium orders ≥ mean Mid orders; H1: mean Premium orders < mean Mid orders. The one-tailed Welch p-value prints as 0.0000 (rounded), below alpha 0.05, so reject H0. Premium averages 325.3695 versus Mid 433.1409. A Type I error would mean concluding Premium listings receive fewer orders on average when their population mean is actually at least as high as Mid's.

Test 2: H0: mean Pizza orders ≥ mean Mughlai orders; H1: mean Pizza orders < mean Mughlai orders. The p-value is 0.4979, so do not reject H0 at alpha 0.05. This is not proof that Pizza performs at least as well or that the cuisines are equal: the test does not establish equivalence. A Type II error would mean failing to detect that Pizza actually has lower mean orders than Mughlai.

City mix could influence both price tier and order volume; the observed association does not establish that changing price causes orders to change.

Source: outputs/part_b_results.txt and outputs/part_b_cuisine_table.csv.
