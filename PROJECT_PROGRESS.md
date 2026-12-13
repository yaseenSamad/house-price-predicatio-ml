# Project Progress — Learning Log

## Current phase: ✅ Project complete (2026-12-13)

All 8 phases done and confirmed. Final model: test RMSE $59,758, MAE $42,127, R² 0.725 (baseline RMSE $113,945).

---

## Concepts learned

| Concept | One-line summary |
|---------|------------------|
| Supervised learning | Learn a mapping from inputs to a known answer using labelled examples. |
| Regression | Supervised learning where the answer is a continuous number (e.g. a price). |
| Feature | An input column the model uses (e.g. `median_income`). |
| Label / target | The column we want to predict (`median_house_value`). |
| Training example | One row: a feature vector plus its label. |
| DataFrame / Series | A table in memory / one column of it (Pandas). |
| Missing values (NaN) | Empty cells; the model can't do math on them, so drop or fill them before training. |
| Rare categories | Too few examples (e.g. 5 `ISLAND` rows) to learn a reliable pattern. |
| Models see only numbers | Column names are for humans; text must be converted to numbers. |
| X and y | X = feature matrix (2-D, rows × features); y = label vector (1-D). Row i of X pairs with row i of y. |
| Data leakage | Letting answer information into the inputs; the model looks perfect in training and fails in reality. |
| ML workflow | Business problem → frame as ML → get data → understand → clean → train → evaluate → improve → deploy → monitor. |
| Mean vs median | Mean = average (pulled by extreme values); median = middle value (robust). Mean ≫ median → right-skewed data. |
| Standard deviation | How far a typical value is from the mean (spread). Very different spreads across features → scaling later. |
| Percentiles | 25% / 50% / 75% of values fall below these; 50% = median. |
| Histogram / distribution | Bar chart of how many rows fall into each value range; shows the shape of a column. |
| Skew, capping, bimodal | Long tail to one side; artificial spike at a limit; two peaks (two groups in the data). |
| Models can't extrapolate beyond training data | Never seen a price above $500,001 → won't predict above it. |
| Scatter plot | One dot per row, feature on x, label on y; the cloud's shape shows the relationship. |
| Positive / no / non-linear relationship | Rising cloud / shapeless cloud / pattern that isn't a straight line. |
| Correlation (Pearson r) | -1 to +1: how strongly two columns move together in a straight line. Blind to curves. |
| Multicollinearity | Features strongly correlated with each other carry the same information. |
| Correlation ≠ causation | Moving together doesn't mean one causes the other. |
| Outlier | A value far from the rest. Ask: error, real-but-extreme, or artificial (capped)? Each needs a different fix. |
| Baseline | The first, simple model; every later improvement is compared against it. |
| Linear equation | prediction = w × x + b; a straight line. |
| Weight (w) | Slope: how much the prediction changes when x goes up by 1. |
| Bias (b) | Intercept: the prediction when x = 0; moves the line up/down. |
| Training | Finding the best values of w and b from the data. |
| Error / residual | prediction − real; positive = too high, negative = too low. |
| MSE (loss / cost) | Average of squared errors. Squaring removes signs and punishes big errors more. Training = minimise it. |
| Derivative / slope | How much the output changes for a tiny change in the input (rise ÷ run). |
| Gradient | The slopes of the MSE with respect to w and b. Sign = which way is uphill; size = how steep. Move the opposite way. |
| Gradient formulas | dMSE/dw = (2/n)·Σ(error·x); dMSE/db = (2/n)·Σ(error). |
| Gradient descent | Repeat: compute gradients → w -= lr·grad_w, b -= lr·grad_b. Walks downhill to the lowest MSE. |
| Learning rate | Step size. Too small = slow; too big = overshoot and diverge. |
| Epoch | One full pass over the training data (one update step here). |
| Loss curve | MSE per epoch; should drop and flatten (convergence). |
| Standard vs chosen | Equation, MSE, gradient formula, update rule are standard recipes; data, starting values, learning rate, epochs are our choices. |
| Multiple features | price = w1·x1 + w2·x2 + … + b; each feature gets its own weight and its own feedback. |
| NumPy array / vectorisation | One maths line works on every element at once — replaces Python loops, much faster. |
| Matrix product `X @ w` | For every row: w1·x1 + w2·x2 + … in one step. Feedback for all weights: (2/n)·Xᵀ·errors. |
| Unit choice (price in $100k) | Keeping numbers small makes gradient descent stable; convert back to dollars at the end. |
| Mean baseline | "Always guess the average price" — a model must beat this to be useful. |
| RMSE | √MSE — the typical error, back in the price's own units (dollars). |
| Feature scaling (standardisation) | (x − mean) / std per column → every feature centred on 0, spread 1. Needed so one learning rate suits all features. |
| Exploding training | Big-number features → giant feedback → weights overshoot → MSE grows every round. |
| `fit` / `predict` | Standard model interface: fit learns from data, predict uses what was learned on new rows. |
| Model = weights + scaling stats | To predict, new rows are scaled with the TRAINING mean/std, in the same feature order. |
| Train/test split | Hide ~20% of rows during training; score on them once → honest estimate for unseen data. |
| Shuffle + seed | Shuffle so both piles look alike; a fixed seed makes the shuffle repeatable. |
| Fit preprocessing on train only | Medians, means, stds come from training rows only — otherwise test info leaks in. |
| MAE | Average size of the miss (dollars); every miss counts equally. |
| R² | 1 − model error ÷ baseline error. 1 = perfect, 0 = no better than guessing the average, < 0 = worse. |
| Underfitting | Model too simple: train and test errors both high and similar. |
| Overfitting | Model memorises training rows: train error low, test error much higher. |
| Learning curve | Train vs test error as training rows grow; the gap shows overfitting. |
| Error analysis | Inspect individual misses to find patterns; each pattern suggests a fix. |
| Predicted-vs-real plot | Perfect model = all dots on the diagonal; a tilted cloud = pulled toward the middle. |
| Extrapolation | A straight line continues forever — extreme inputs can give impossible outputs (negative prices). |
| Scikit-learn | Standard Python ML library; ready-made versions of scaling, models, splitting, metrics. |
| `coef_` / `intercept_` | Scikit-learn's names for weights / bias. |
| `StandardScaler` | fit = learn mean/std from train; transform = apply (x − mean)/std. |
| Direct solution (least squares) | Formula that computes the bottom of the MSE bowl in one step — no learning rate or epochs. |
| Stochastic gradient descent | Update after every single row instead of after averaging all rows. |
| Pipeline | Chains preprocessing + model in one object; fit on train, predict replays every step on new data. |
| K-fold cross-validation | Split training rows into k folds; train on k−1, score on the rest, k times; report mean ± std. |
| Experiment tracking | Record every run (what changed + score) so you know which idea helped. |
| One-hot encoding | One 0/1 column per category; for categories without order (never label them 0,1,2…). |
| Feature engineering | Build better inputs from existing columns using domain knowledge (e.g. ratios). |
| Log transform | Squashes long tails (×10 → +1) so extreme values stop dominating. |
| Polynomial features | Add squares (curves) and pair products (interactions) so a linear model can bend. |
| Interaction | Effect of one feature depends on another (e.g. latitude × longitude = a place). |
| Regularisation / Ridge | Minimise MSE + alpha × Σweights²; penalises big weights to reduce overfitting. |
| alpha | Ridge's penalty strength (hyperparameter): 0 = plain regression, too big = underfitting. |
| Hyperparameter tuning | Try several settings, keep the one with the best cross-validated score. |
| Fair comparison | Score competing versions on the same validation rows; changing the exam fakes improvements. |
| Serialising a model | Saving the fitted pipeline (all learned numbers) to a file, e.g. with joblib, so an app can load it without retraining. |
| Model serving | Load the saved model once at start-up; each request → validate → predict → respond. |
| Input validation | Reject inputs outside the training range so the model isn't forced to extrapolate. |
| Behaviour tests for ML | Test expected directions (richer → pricier, inland → cheaper), not exact numbers. |
| Unit conversion at the edge | The UI speaks the user's language ($60,000); convert to the model's units (6.0) before calling it. |
| Docker image / container | Image = packaged app + everything it needs; container = a running copy. Same behaviour on any machine. |
| Multi-stage build | Build with heavy tools (Node), ship only the result (static files + nginx) → small image. |
| docker compose | Describe several containers and how they connect; start all with one command. |
| Weights after scaling | Comparable sizes; but correlated features (multicollinearity) can get odd-signed weights. |

## Decisions

- **Dataset: California Housing.** Real data with real problems (missing values, capped
  values, a categorical column, skewed distributions) — good for learning, but small
  enough to train from scratch on a laptop in seconds.
- **Raw data is git-ignored.** Datasets are downloaded via a documented command, keeping
  the repo small and the data source traceable.
- **Scikit-learn only from Phase 6.** Phases 1–5 built everything from scratch; Phase 6 adds scikit-learn to compare.
- **Data-cleaning plan (from Phase 2, Lesson 2.5):**
  - Capped prices (965 rows at 500,001): kept. Phase 7.5 showed dropping them hurts overall CV RMSE ($59.65k → $60.8k). App must note predictions near $500k+ are less reliable.
  - Capped age (52) and income (15): keep.
  - Huge neighbourhoods (real, not errors): keep; add ratio features (rooms per household etc.) in Phase 7.
  - Missing `total_bedrooms` (207): filled with the median (435) in Phase 4, Lesson 4.3 — needed earlier than planned. In Phase 5, compute the median and scaling stats from the training split only (avoid leakage).
- **Phase 5 baseline (test set, seed 42):** RMSE $70,426, MAE $50,712, R² 0.618 — every later model is compared to this.
- **Final model (Phase 7):** `models/house_price_model.joblib` expects the 9 raw input columns; it references `src.features.add_ratio_features`, so the API must be able to import `src`.
- **Model selection rule (from Phase 6):** compare ideas with 5-fold cross-validation on the training set; use the test set only once, at the end. CV baseline: RMSE $69,576 ± $1,177.
- **Phase 7 to-do from error analysis:** encode `ocean_proximity`; ratio features (rooms/household, people/household, bedrooms/room); try removing capped prices; consider Ridge.
- **Pace (from Phase 1, Lesson 5):** routine Pandas/Matplotlib code is given with
  explanations; the from-scratch ML math and algorithm (Phases 3–4) stay hands-on.

## Open questions / notes from the learner

_(add your own notes here)_

---

## Completed phases

### ✅ Phase 8 — Full-Stack Application (completed 2026-12-13)

Goal: users enter neighbourhood details in a web form → our saved model (not an LLM) returns a price.

- [x] Lesson 8.1 — FastAPI backend in `backend/app/`: model loaded once at start-up, `GET /health`, `GET /model-info`, `POST /predict`. Pydantic validation (ranges from training data, allowed ocean values, bedrooms ≤ rooms, households ≤ population); bad input → 422. Pinned versions in `backend/requirements.txt`
- [x] Lesson 8.2 — 17 pytest tests (`backend/tests/test_api.py`), all passing. Tests found a real model limitation: above income ~12 the degree-2 curve bends down (few, 84% capped rows) → API now warns for income ≥ 10 or price ≥ $400k
- [x] Lesson 8.3 — Angular 22 app in `frontend/`: reactive form with the same ranges + consistency checks as the API, income entered in dollars and converted to $10k units, result shows price ± typical error and warnings. `/api` dev proxy → FastAPI (no CORS needed). 6 Vitest tests pass; verified in the browser: example → $324,564 (±$59,758), out-of-range income blocked
- [x] Lesson 8.4 — Docker: `backend/Dockerfile` (python:3.14-slim, non-root user, copies backend/ + src/ + models/), `frontend/Dockerfile` (multi-stage: Node build → nginx; nginx proxies /api → backend), `docker-compose.yml` with backend health check. `docker compose up --build` → app on :8080 verified in browser ($324,564 coastal, $293,590 inland)
- [x] Learner confirmed understanding → project complete

### ✅ Phase 7 — Model Improvement (completed 2026-12-12)

Notebook: `notebooks/07_model_improvement.ipynb`

Goal: fix the weak spots found in Lesson 5.4, one experiment at a time, measured with 5-fold cross-validation
(CV baseline RMSE $69,576). Test set used only once, at the end.

- [x] Lesson 7.1 — Experiment tracking (`experiments/phase7_experiments.csv`) + one-hot `ocean_proximity`: CV $69,576 → $68,668. INLAND ≈ $40k cheaper than coastal, all else equal
- [x] Lesson 7.2 — Ratio features in `src/features.py` (rooms/household, bedrooms/room, people/household): CV → $67,875
- [x] Lesson 7.3 — Log of 7 skewed features: CV → $66,576. Degree-2 polynomial features (152 columns): CV → $59,669 ± $538 (biggest jump). Degree 3 (968 columns) overfits: train $51.8k vs CV $74.3k ± $17.5k
- [x] Lesson 7.4 — Ridge (MSE + alpha × Σw²), alpha sweep 0–10,000 on degree 2 and 3. Degree 3: alpha 1,000 tames it ($72.8k ± $18k → $61.7k ± $4.3k; max weight $1.6M → $20k). Degree 2 barely changes. Best: degree 2 + Ridge(1), CV $59,650 ± $537
- [x] Lesson 7.5 — Capped-price experiment, fair comparison (same validation rows). Drop capped: normal rows $53.1k (vs $53.9k) but capped rows $144.8k (vs $128.4k), all rows $60.8k (vs $59.65k) → rejected, keep capped rows
- [x] Lesson 7.6 — Final pipeline (ratios → fill/log/scale/one-hot → poly2 → scale → Ridge(1)) on raw columns. Test set used once: RMSE $70,426 → $59,758, MAE $50,712 → $42,127, R² 0.618 → 0.725, within $50k 61% → 71%, negative predictions 15 → 1. Saved `models/house_price_model.joblib` + `models/model_info.json`

### ✅ Phase 6 — Scikit-learn Implementation and Comparison (completed 2026-12-12)

Notebook: `notebooks/06_scikit_learn_comparison.ipynb`

Goal: rebuild the Phase 5 model with scikit-learn and check it matches ours — same data split, same features.

- [x] Lesson 6.1 — `StandardScaler` + `LinearRegression` on the same split: same means/stds, weights match to ~3 decimals (9 decimals with 5,000 epochs), test RMSE $70,425 vs ours $70,426, R² 0.618 both. Our model is correct
- [x] Lesson 6.2 — Our code ↔ scikit-learn map. `LinearRegression` = direct least-squares solution (no lr/epochs, 1 ms vs ours 25 ms); `SGDRegressor` = per-row gradient descent, 8 passes, RMSE $70,492
- [x] Lesson 6.3 — Pipeline (`SimpleImputer` → `StandardScaler` → `LinearRegression`) on raw data: test RMSE $70,425, handles missing inputs. 5-fold CV on training set: RMSE $69,576 ± $1,177 (folds $67.6k–$70.9k)

### ✅ Phase 5 — Model Training and Evaluation (completed 2026-12-12)

Notebook: `notebooks/05_training_and_evaluation.ipynb`

Goal: measure the model honestly on data it has never seen.

- [x] Lesson 5.1 — Train/test split from scratch (`src/split.py`, seed 42): 16,512 train / 4,128 test, no overlap. Bedroom median (435) and scaling from train only. RMSE train $69,504 vs test $70,426
- [x] Lesson 5.2 — Metrics from scratch (`src/metrics.py`). Test: MAE $50,712, RMSE $70,426, R² 0.618. Baseline test: MAE $90,501, RMSE $113,945, R² 0.0
- [x] Lesson 5.3 — Overfitting vs underfitting via a learning curve. 10 training rows: train $10k vs test $124k (memorised). 16,512 rows: train $69.5k vs test $70.4k (gap $921). Diagnosis: our model underfits → fix with better features in Phase 7
- [x] Lesson 5.4 — Error analysis on test set: 61% within $50k, 11% off by >$100k. Patterns: cheap +$32k / $400–500k −$125k (pulled to middle); capped rows RMSE $150.6k vs $64.7k others; INLAND too high, coast too low; 15 negative predictions (worst: population 35,682 → −$782k). Fixes queued for Phase 7

### ✅ Phase 4 — Linear Regression From Scratch (completed 2026-12-12)

Notebook: `notebooks/04_linear_regression_from_scratch.ipynb`

Same guessing game as Phase 3, rewritten with NumPy so it runs on all 20,640 real rows at once. No scikit-learn.

- [x] Lesson 4.1 — NumPy replaces loops: arrays, vectorised maths, `np.mean`, matrix `X @ w`. Toy results identical to Phase 3 (w=0.52, b=0.94; two-feature 0.4/0.2/0.3)
- [x] Lesson 4.2 — First real model: `median_income` → price (price in $100k units, lr 0.01, 5000 epochs). Learned w=0.418, b=0.451 → +$41.8k per +$10k income. RMSE $83.7k vs always-guess-the-average baseline $115.4k
- [x] Lesson 4.3 — All 8 numeric features (code by mentor). Filled 207 missing bedrooms with median (435). Raw features → MSE explodes (2.8e11 → 2.4e55 in 5 epochs). Standardised `(x − mean)/std` → lr 0.1, 1000 epochs, RMSE $69.7k. Biggest weights: income +0.755, latitude −0.907, longitude −0.854; `total_rooms` negative = multicollinearity
- [x] Lesson 4.4 — Reusable `LinearRegressionScratch` class in `src/linear_regression.py` (`fit` / `predict`, scaling stored inside). Matches 4.3 exactly (RMSE $69,658). Example LA neighbourhood, income $60k → $306,985

Key result: own NumPy model, 8 scaled numeric features, RMSE $69,658 on training data (baseline $115,393). Reusable class: `src/linear_regression.py`.

### ✅ Phase 3 — Linear Regression Mathematics (completed 2026-12-12)

Notebook: `notebooks/03_linear_regression_math.ipynb`

Hands-on phase: the learner writes the code and does the calculations.

- [x] Lesson 3.1 — The linear equation: weight, bias, prediction (code written by mentor on request; w=0.5, b=1 on toy data → errors ±0.1). Pending: learner retypes `predict()` from memory
- [x] Lesson 3.2 — Measuring error: Mean Squared Error (MSE) (code written by mentor on request). MSE: A (0,0)=6.798, B (1,0)=0.718, C (0.5,1)=0.008, D (0.5,1.1)=0.018
- [x] Lesson 3.3 — Derivatives and gradients (intuition first; code written by mentor). MSE-vs-w bowl; slope by nudging ≈ gradient formula (w=0.3 → −4.48, w=0.7 → +4.32, w=0.5 → −0.08)
- [x] Lesson 3.4 — Gradient descent, learning rate, parameter updates (code written by mentor). From w=0,b=0 with lr=0.05 → w=0.52, b=0.94, MSE 0.0072 after ~500 epochs. lr 0.001 too slow, 0.1 diverges (MSE explodes)
- [x] Lesson 3.4b — Phase 3 re-explained simply as a guessing game (guess → check → feedback → adjust); full hand walkthrough of rounds 1–2 on toy data; clarified toy data is made up (vs 5 real rows)
- [x] Lesson 3.5 — Multiple features: one w per feature (code written by mentor). Two-feature toy data rediscovered hidden rule w1=0.4, w2=0.2, b=0.3 (lr 0.02, 5000 rounds)

Key idea: training = guess → check (MSE) → feedback (gradient) → adjust (w −= lr × gradient), repeated. Equation, MSE, gradients and update rule are standard; data, start values, learning rate and epochs are our choices.

### ✅ Phase 2 — Exploratory Data Analysis (completed 2026-12-09)

Notebook: `notebooks/02_exploratory_data_analysis.ipynb`

- [x] Lesson 2.1 — Summary statistics: mean, median, standard deviation, min, max (answers explained by mentor on request). Findings: price mean $206,856 > median $179,700 → right-skewed; `total_bedrooms` count 20,433 (207 missing); price max 500,001 looks capped
- [x] Lesson 2.2 — Distributions and histograms (run and explained by mentor on request). Findings: right-skewed counts (rooms, bedrooms, population, households); capped spikes at price 500,001 (965 rows) and age 52 (1,273 rows); two location peaks (LA, SF Bay Area)
- [x] Lesson 2.3 — Relationships with price: scatter plots (run and explained by mentor). Findings: `median_income` strong positive; `total_rooms` weak; `housing_median_age` none; location strong but non-linear (coast = expensive); INLAND median ≈ $108k vs coastal ≈ $215k–$234k
- [x] Lesson 2.4 — Correlation (run and explained by mentor). Findings: `median_income` 0.69 (strongest); all others < 0.15; lat/long near 0 despite location mattering (non-linear); rooms/bedrooms/population/households inter-correlated 0.86–0.98 (redundant)
- [x] Lesson 2.4b — Correlation re-explained from zero (ice cream / jackets / pens) and how to read the heatmap; check questions 3/3 correct
- [x] Lesson 2.5 — Outliers, capped values and missing values (run and explained by mentor). See decisions below

Key findings: `median_income` is the main predictor (r = 0.69); location/ocean proximity matter but non-linearly;
size columns are redundant; 965 capped prices and 207 missing bedrooms. Cleaning plan is under **Decisions**.

### ✅ Phase 1 — Problem Understanding and Dataset Exploration (completed 2026-12-09)

Notebook: `notebooks/01_problem_and_data_exploration.ipynb`

- Lesson 1 — What ML is; supervised learning; features vs label; training vs prediction
- Lesson 2 — Regression vs classification (5/5 check questions correct)
- Lesson 3 — Meeting the real dataset: row = neighbourhood, income unit = $10k, text columns need converting
- Lesson 4 — Tools set up (venv, pandas 3.1.2, numpy 2.5.5, Jupyter); dataset downloaded. scikit-learn 1.10.0 added in Phase 6
- Lesson 5 — First look with Pandas (Exercises 1.1–1.4)
- Lesson 6 — X vs y split (Exercise 1.5); data leakage; real-world ML workflow

Key findings:

| Finding | Why it matters |
|---|---|
| 20,640 rows × 10 columns; 1 row = 1 neighbourhood | We predict a neighbourhood's median price |
| `ocean_proximity` is text | Must be converted to numbers before training |
| `total_bedrooms` has 207 missing values (1.0%) | Must be dropped or filled before training |
| `ISLAND` has only 5 rows | Too few examples to learn a reliable pattern |
| Location affects price non-linearly (coastline) | Raw longitude/latitude suit a linear model poorly → feature engineering (Phase 7) |

Deferred: bonus exercise on capped values → Phase 2, Lesson 2.5.

## Pending phases

_None — Phase 8 is the last phase._
