**Course:** CSCU9M5 Introduction to Machine Learning  
**Title:** Urban Infrastructure Failure Risk  
**Student ID:** 30068298  

---

### 1. Project Methodology

We split the 456 urban infrastructure records (`failure` in {0, 1}) 70%/15%/15% via stratified sampling: training (`319`), validation (`68`), and test (`69`). Each split keeps the same class ratio, and the test set stays locked until the end. Dropping IDs, training-set imputation, outlier capping, one-hot encoding, and scaling all run inside one `sklearn.pipeline.Pipeline`, so validation and test stats never leak. We trained 18 models across Logistic Regression, Decision Trees, and Multi-Layer Perceptron Neural Networks (six settings each) on the training split and compared them on validation. The top model is refitted on combined training and validation data, then tested once.

---

### 2. Data Understanding

Across 456 records (11 predictors and `failure`), 288 are intact (63%) and 168 failed (37%), so oversampling is not needed. Missing values are rare: `infrastructure_age` (4), `moisture_stress` (3), `recent_precipitation` (2), `structural_mass_ratio` (1), and `vibration_exposure` (1). Two columns need care. `inspector_id` labels staff with integers 1 to 11. Treating IDs as numbers implies inspector 11 is eleven times inspector 1, and that distorts linear weights and distances. Meanwhile, `vibration_exposure` stays packed between 4.74 and 5.25 (mean 4.96, SD 0.08), so there is little spread for a classifier to use.

| Variable | Type / Role | Missing | Key Observation & Treatment |
|---|---|---|---|
| `inspector_id` | Identifier (1–11) | 0 | Staff code; dropped from features to avoid a false numeric scale, kept for bias checks |
| `material_flexibility` | Numeric | 0 | Mean 32.6, 75th pct 34.0, max 91.2; capped at 40 |
| `structural_mass_ratio` | Numeric | 1 | Training median; standardised |
| `recent_precipitation` | Numeric | 2 | Training median; standardised |
| `infrastructure_age` | Numeric | 4 | Training median; standardised |
| `surface_debris` | Numeric | 0 | Complete numeric; standardised |
| `vibration_exposure` | Numeric | 1 | Mean 4.96, SD 0.08 (near-zero spread); median-imputed |
| `asset_density` | Numeric | 0 | Complete numeric; standardised |
| `moisture_stress` | Numeric | 3 | Training median; standardised |
| `inspection_season` | Categorical (4 classes) | 0 | One-hot encoded (4 binary columns) |
| `inspection_window` | Categorical (4 classes) | 0 | One-hot encoded (4 binary columns) |
| `failure` | Binary Target (0 / 1) | 0 | 288 intact (63%) vs. 168 failed (37%); stratification key |

---

### 3. Data Preparation

In `material_flexibility`, a right tail pushes the max to 91.2 even though the mean is 32.6 and the 75th percentile is 34.0. So we capped values above 40 at 40 during preprocessing. Before-and-after histograms show this trims the extreme tail while leaving everything below the third quartile intact. We drop `inspector_id` before fitting because it records staff, not asset condition. Missing values in the five numeric columns use training-split medians, and categorical columns use the mode. `inspection_season` (four levels) and `inspection_window` (three levels) expand into seven one-hot columns, then `StandardScaler` scales the matrix inside the pipeline.

---

### 4. Modelling

We trained 18 candidates on the training split and compared them on validation. `Logistic Regression` (`C=0.1, L2`) won with F1 `0.960` and ROC-AUC `0.987`. Raw accuracy is misleading here: under a 63:37 split, always predicting zero gets 63% accuracy while missing every failure. So we selected models by F1 and ROC-AUC, while logging accuracy, precision, and recall. Each family tested six settings. Logistic Regression swept `C` (0.01, 0.1, 1, 10) using L2 (`lbfgs`) and L1 (`liblinear`). Decision Trees varied `max_depth` (3, 5, 7, None), `min_samples_leaf` (1, 2, 5, 10), and `ccp_alpha` (0, 0.01). `MLPClassifier` paired early stopping with `hidden_layer_sizes` (`(8,)`, `(16, 8)`, `(32, 16)`, `(64, 32)`), L2 `alpha` (1e-4, 1e-3), and `learning_rate_init` (0.001, 0.01). Best validation scores were F1 `0.960` (ROC-AUC `0.987`) for Logistic Regression, F1 `0.898` (`0.950`) for Decision Trees, and F1 `0.906` (`0.972`) for Neural Networks. Based on its top validation F1 (`0.960`), we refitted `Logistic Regression` on the merged `387` training and validation records.

---

### 5. Results and Errors

Tested once on the `69` held-out records, `Logistic Regression` reached F1 `0.844`, ROC-AUC `0.942`, accuracy `0.899`, precision `0.950`, and recall `0.760`. Its 2×2 confusion matrix splits into `43` true negatives, `1` false positive, `6` false negatives, and `19` true positives. In practice, those errors cost very differently. A false alarm sends crews to an intact asset and wastes budget. A missed failure leaves damage unchecked until water or power fails. That means deployment favours recall (`0.76`) while keeping precision at `0.95`.

---

### 6. Insights

All three model families—linear, tree, and neural—rank `surface_debris` and `asset_density` as the main failure drivers. Logistic Regression weights, Decision Tree `feature_importances_`, and Neural Network permutation importances all put them on top. By contrast, `vibration_exposure` adds minimal signal because its 0.08 standard deviation leaves little spread. Test accuracy by `inspector_id` (1–11) runs from `0.667` (inspector `7`) to `1.000` (inspector `3`), pointing to a measurable bias across staff. Linear models are also easier to check. Each unit change in `surface_debris` shifts failure odds by `91.7%`, whereas neural networks give engineers no direct coefficient to trace.

---

### 7. References

[1] Cox, D. R. (1958). The regression analysis of binary sequences. *Journal of the Royal Statistical Society: Series B (Methodological)*, 20(2), 215-232.

[2] Breiman, L., Friedman, J. H., Olshen, R. A., & Stone, C. J. (1984). *Classification and Regression Trees*. Wadsworth & Brooks/Cole.

[3] Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830.

[4] LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. *Nature*, 521(7553), 436-444.
