**Course:** CSCU9M5 Introduction to Machine Learning  
**Title:** Urban Infrastructure Failure Risk  
**Student ID:** 30068298  

---

### 1. Project Methodology

Across 456 urban infrastructure inspection records, binary `failure` ({0, 1}) is split 70%/15%/15% via stratified sampling into training (`319` samples), validation (`68` samples), and held-out test (`69` samples) partitions that preserve class ratios across every subset. The test split stays locked until final evaluation. To keep validation and test statistics out of preprocessing, every step—dropping identifiers, training-set imputation, outlier capping, one-hot encoding, and feature scaling—runs inside a single `sklearn.pipeline.Pipeline`. Logistic Regression, Decision Trees, and Multi-Layer Perceptron Neural Networks each span six hyperparameter settings, giving 18 candidate models benchmarked on the validation split. Only the top configuration advances. That winner is retrained on the combined training and validation records for one final pass on the test set.

---

### 2. Data Understanding

Out of 456 observations spanning 11 predictors and the binary `failure` target, 288 records are intact (63%) and 168 represent failures (37%), with sparse missing entries restricted to `infrastructure_age` (4), `moisture_stress` (3), `recent_precipitation` (2), `structural_mass_ratio` (1), and `vibration_exposure` (1). Class oversampling is therefore unnecessary. By contrast, `inspector_id` takes integer codes from 1 to 11 to label individual field staff rather than a continuous measurement; treating those labels as numbers would imply that inspector 11 carries eleven times the numeric weight of inspector 1 and warp linear coefficients and distance metrics. As for `vibration_exposure`, sensor readings stay tightly clustered between 4.74 and 5.25 around a 4.96 mean and 0.08 standard deviation. Near-zero spread leaves little signal for a classifier to exploit.

| Variable | Type / Role | Missing | Key Observation & Treatment |
|---|---|---|---|
| `inspector_id` | Identifier (1–11) | 0 | Nominal staff code; excluded from model features to avoid a false ordinal scale, but kept as a grouping column for post-hoc bias analysis |
| `material_flexibility` | Numeric | 0 | Mean 32.6, 75th pct 34.0, max 91.2; capped at 40 |
| `structural_mass_ratio` | Numeric | 1 | Imputed with training median; standardised |
| `recent_precipitation` | Numeric | 2 | Imputed with training median; standardised |
| `infrastructure_age` | Numeric | 4 | Imputed with training median; standardised |
| `surface_debris` | Numeric | 0 | Complete continuous feature; standardised |
| `vibration_exposure` | Numeric | 1 | Mean 4.96, SD 0.08 (near-zero variance); median-imputed |
| `asset_density` | Numeric | 0 | Complete continuous feature; standardised |
| `moisture_stress` | Numeric | 3 | Imputed with training median; standardised |
| `inspection_season` | Categorical (4 classes) | 0 | One-hot encoded (4 dummy features) |
| `inspection_window` | Categorical (4 classes) | 0 | One-hot encoded (4 dummy features) |
| `failure` | Binary Target (0 / 1) | 0 | 288 intact (63%) vs. 168 failed (37%); stratification key |

---

### 3. Data Preparation

Right-tail skew in `material_flexibility` pushes its maximum to 91.2 despite a mean of 32.6 and a 75th percentile of 34.0, so values above 40 are winsorised at 40 during preprocessing. Pre- and post-cleaning histograms confirm that this cap strips out extreme leverage while leaving observations below the third quartile intact. Because `inspector_id` tracks staff identity rather than structural condition, it is excluded before fitting, and missing entries across the five incomplete numeric attributes take medians computed solely on the training split, with modal imputation configured for categorical columns. Both `inspection_season` and `inspection_window` expand from four categories each into eight one-hot binary indicators. `StandardScaler` standardises the resulting feature matrix inside the pipeline.

---

### 4. Modelling

Validation benchmarking across 18 candidate pipelines puts `Logistic Regression` (`C=0.1, L2`) ahead of all alternatives with a validation F1-score of `0.960` and a ROC-AUC of `0.987`. Raw accuracy cannot govern selection here. Under a 63:37 class split, a trivial all-zero rule already scores 63% accuracy while missing every failure, so F1-score and ROC-AUC serve as the selection criteria with accuracy, precision, and recall logged for diagnostics. Each family spans six tuned settings: Logistic Regression sweeps regularisation `C` across 0.01, 0.1, 1, and 10 using L2 (`lbfgs`) and L1 (`liblinear`) solvers; Decision Trees grid-search `max_depth` (3, 5, 7, None), `min_samples_leaf` (1, 2, 5, 10), and `ccp_alpha` (0, 0.01); and `MLPClassifier` Neural Networks pair early stopping with `hidden_layer_sizes` (`(8,)`, `(16, 8)`, `(32, 16)`, `(64, 32)`), L2 `alpha` (1e-4, 1e-3), and `learning_rate_init` (0.001, 0.01). Best-per-family validation scores reach F1 `0.960` (ROC-AUC `0.987`) for Logistic Regression, F1 `0.898` (ROC-AUC `0.953`) for Decision Trees, and F1 `0.906` (ROC-AUC `0.980`) for Neural Networks. Ranked by peak validation F1-score (`0.960`), `Logistic Regression` is refitted on the merged training and validation set of `387` samples.

---

### 5. Results and Errors

Tested once on the `69` held-out observations, the retrained `Logistic Regression` classifier yields an F1-score of `0.844`, ROC-AUC of `0.942`, accuracy of `0.899`, precision of `0.950`, and recall of `0.760`, splitting its 2×2 confusion matrix into `43` true negatives, `1` false positives, `6` false negatives, and `19` true positives. Those errors carry asymmetric field costs. Raising a false alarm dispatches inspection crews to intact structures and burns operational budget. Missing a real failure leaves degrading municipal assets unaddressed until water or power outages occur, so deployment favours high recall (`0.76`) while keeping precision at `0.95`.

---

### 6. Insights

Cross-model attribution ranks `surface_debris` and `asset_density` as the dominant failure drivers across linear, tree-based, and neural pipelines. Absolute Logistic Regression coefficients, Decision Tree `feature_importances_`, and Neural Network permutation importances all place `surface_debris` and `asset_density` ahead of the remaining predictors, while `vibration_exposure` contributes `minimal` signal because its 0.08 standard deviation leaves minimal spread. Grouping test accuracy by `inspector_id` (1–11) spans from `0.667` for inspector `7` to `1.000` for inspector `3`, indicating `a measurable` systematic bias across field personnel. Auditability separates linear models from neural networks. Each unit change in `surface_debris` shifts failure odds by `91.7%` under Logistic Regression, whereas Neural Networks provide no direct coefficient path for engineers reviewing individual risk scores.

---

### 7. References

[1] Cox, D. R. (1958). The regression analysis of binary sequences. *Journal of the Royal Statistical Society: Series B (Methodological)*, 20(2), 215-232.

[2] Breiman, L., Friedman, J. H., Olshen, R. A., & Stone, C. J. (1984). *Classification and Regression Trees*. Wadsworth & Brooks/Cole.

[3] Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830.

[4] LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. *Nature*, 521(7553), 436-444.
