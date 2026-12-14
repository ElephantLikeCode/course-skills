# A one-dimensional threshold classifier

This synthetic experiment uses the bundled training data and the V2 test split. The classifier predicts 1 for inputs at or above a learned integer threshold and 0 otherwise.

## Table 1 · V2 test performance

| Model | Accuracy | Test count |
| --- | ---: | ---: |
| Threshold classifier | 100% | 5 |

## Method

Fit the threshold on the training data using the fewest mistakes. Break ties by choosing the smallest threshold. Evaluate exact-match accuracy on V2. There is no random initialization. Run `python fit.py` from this folder. The script uses only the standard library and prints JSON. The package includes an older result for comparison.
