**Course:** CSCU9M5 Introduction to Machine Learning  
**Title:** Urban Infrastructure Failure Risk  
**Student ID:** 30068298  

---

### 1. Project Methodology

We split the 456 urban infrastructure records (`failure` in {0, 1}) 70%/15%/15% via stratified sampling: training (`319`), validation (`68`), and test (`69`). Each split maintains similar class proportions, and the test set stays held out until final evaluation. Identifier removal and fixed-threshold outlier capping precede modelling, while missing-value imputation, one-hot encoding, and numeric scaling fit inside one `sklearn.pipeline.Pipeline` on training data only. We trained 18 models across Logistic Regression, Decision Trees, and Multi-Layer Perceptron Neural Networks (six settings each) on the training split and compared them on validation. The top model is refitted on combined training and validation data, then tested once.

---

### 2. Data Understanding

Across 456 records (11 predictors and `failure`), 288 are intact (63%) and 168 failed (37%). Missing values are rare: `infrastructure_age` (4), `moisture_stress` (3), `recent_precipitation` (2), `structural_mass_ratio` (1), and `vibration_exposure` (1). Two columns need care. `inspector_id` labels staff with integers 1 to 11; treating nominal IDs as numeric values introduces an arbitrary ordering and scale rather than a physical measurement, so we exclude it from model features. Meanwhile, `vibration_exposure` stays within a narrow range from 4.74 to 5.25 (mean 4.96, SD 0.08).

| Variable | Type / Role | Missing | Key Observation & Treatment |
|---|---|---|---|
| `inspector_id` | Identifier (1–11) | 0 | Staff code; excluded from features to avoid an arbitrary numeric scale, kept for grouped accuracy checks |
| `material_flexibility` | Numeric | 0 | Mean 32.6, 75th pct 34.0, max 91.2; capped at 40 |
| `structural_mass_ratio` | Numeric | 1 | Training median; standardised |
| `recent_precipitation` | Numeric | 2 | Training median; standardised |
| `infrastructure_age` | Numeric | 4 | Training median; standardised |
| `surface_debris` | Numeric | 0 | Complete numeric; standardised |
| `vibration_exposure` | Numeric | 1 | Mean 4.96, SD 0.08; training median; standardised |
| `asset_density` | Numeric | 0 | Complete numeric; standardised |
| `moisture_stress` | Numeric | 3 | Training median; standardised |
| `inspection_season` | Categorical (4 levels) | 0 | One-hot encoded (4 binary columns) |
| `inspection_window` | Categorical (3 levels) | 0 | One-hot encoded (3 binary columns) |
| `failure` | Binary Target (0 / 1) | 0 | 288 intact (63%) vs. 168 failed (37%); stratification key |

---

### 3. Data Preparation

In `material_flexibility`, a right tail pushed the maximum to 91.2 despite a mean of 32.6 and a 75th percentile of 34.0, so we capped values above 40 at 40 during preprocessing, leaving values below 40 (including everything below the third quartile) unchanged. We dropped `inspector_id` before fitting because it records staff rather than asset condition. Missing values in the five incomplete numeric columns were imputed with training-split medians, while categorical columns used the training mode. `inspection_season` (four levels) and `inspection_window` (three levels) expanded into seven one-hot columns, and `StandardScaler` scaled the numeric features inside the pipeline.

---

### 4. Modelling

We trained 18 candidates on the training split and compared them on validation. `Logistic Regression` (`C=0.1, L2`) won with F1 `0.960` and ROC-AUC `0.987`. Raw accuracy is misleading here: under a 63:37 split, an all-zero baseline reaches about 63% accuracy while missing every failure. So we ranked models by validation F1 while logging ROC-AUC, accuracy, precision, and recall. Each family tested six settings. Logistic Regression swept `C` (0.01, 0.1, 1, 10) using L2 (`lbfgs`) and L1 (`liblinear`). Decision Trees varied `max_depth` (3, 5, 7, None), `min_samples_leaf` (1, 2, 5, 10), and `ccp_alpha` (0, 0.01). `MLPClassifier` paired early stopping with `hidden_layer_sizes` (`(8,)`, `(16, 8)`, `(32, 16)`, `(64, 32)`), L2 `alpha` (1e-4, 1e-3), and `learning_rate_init` (0.001, 0.01). The top-F1 configuration in each family reached F1 `0.960` (ROC-AUC `0.987`) for Logistic Regression, F1 `0.898` (`0.950`) for Decision Trees, and F1 `0.906` (`0.972`) for Neural Networks. Based on its top validation F1 (`0.960`), we refitted `Logistic Regression` on the merged `387` training and validation records.

---

### 5. Results and Errors

Tested once on the `69` held-out records, `Logistic Regression` reached F1 `0.844`, ROC-AUC `0.942`, accuracy `0.899`, precision `0.950`, and recall `0.760`. Its 2×2 confusion matrix splits into `43` true negatives, `1` false positive, `6` false negatives, and `19` true positives. Operationally, false alarms and missed failures may carry different consequences—unnecessary follow-up checks versus unflagged defects—though field costs and alternative decision thresholds were not evaluated here.

---

### 6. Insights

In the final Logistic Regression model, `surface_debris` and `asset_density` show the largest absolute coefficients among the numeric predictors; feature importances were not extracted for Decision Trees or Neural Networks. By contrast, `vibration_exposure` carries a small Logistic Regression coefficient, though its standalone contribution was not tested via ablation. Across `inspector_id` (`1–11`), test accuracy spans from `0.667` (inspector `7`) to `1.000` (achieved by six inspectors, including inspector `3`)—a `33.3` percentage-point difference; with only `1` to `11` test records per group and no controls for asset differences, this spread cannot be attributed to staff bias. On model transparency, Logistic Regression yields direct feature coefficients: holding other variables constant, a one-unit increase in the standardised `surface_debris` input multiplies failure odds by `1.92` (`91.7%` higher odds), whereas the neural network offers no single feature-level coefficient.

---

### 7. References

[1] Cox, D. R. (1958). The regression analysis of binary sequences. *Journal of the Royal Statistical Society: Series B (Methodological)*, 20(2), 215-232.

[2] Breiman, L., Friedman, J. H., Olshen, R. A., & Stone, C. J. (1984). *Classification and Regression Trees*. Wadsworth & Brooks/Cole.

[3] Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830.

[4] LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. *Nature*, 521(7553), 436-444.
