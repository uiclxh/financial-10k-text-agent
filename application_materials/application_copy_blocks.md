# Application Copy Blocks

These versions are intentionally specific and defensible. Select the lines that fit
the target programme; do not use all of them in every application.

## CV - two-bullet compact version

- Designed and implemented an auditable Python pipeline linking 500 SEC 10-K filings
  to forward 20-day realized-volatility labels using acceptance timestamps, rolling
  train/validation/test splits, and a 20-trading-day embargo.
- Built train-window-only financial-text features and evaluated a preregistered Ridge
  specification with Rank IC, feature ablation, clustered bootstrap inference, and
  automated leakage/coverage audits; obtained a 0.2395 OOS Rank IC while explicitly
  reporting that tradable alpha was not established.

## CV - three-bullet technical version

- Designed an end-to-end financial NLP research pipeline covering SEC filing
  ingestion, Item-level parsing, forward-label construction, temporal splits,
  model evaluation, and reproducible audit artifacts.
- Engineered Loughran-McDonald tone features and train-window-only TF-IDF/SVD
  representations; produced 8,133 OOS prediction records across a fixed 50-company
  v4 evaluation package.
- Evaluated preregistered and exploratory specifications using Rank IC, feature
  ablation, industry-neutral diagnostics, clustered bootstrap inference, and
  multiple-testing controls; maintained automated tests and GitHub Actions CI.

## SOP paragraph - quantitative finance / financial engineering

In the Financial 10-K Text Agent project, I designed an empirical pipeline to test
whether annual-report disclosures contain forward-looking information about firm
risk. I linked SEC acceptance timestamps to future 20-day realized-volatility
labels, enforced rolling train/validation/test splits with an embargo, and fitted
text representations only inside each training window. I then evaluated the models
using Rank IC, feature ablation, industry-neutral diagnostics, clustered bootstrap
inference, and automated leakage checks. The preregistered Ridge specification
produced positive out-of-sample volatility-ranking evidence, while the portfolio
test did not establish tradable alpha. Learning to distinguish a statistically
interesting signal from an investable claim strengthened my interest in rigorous
quantitative research, especially the interaction between financial data design,
model validation, and risk measurement.

## SOP final-sentence variants

- **FinTech:** This work motivated me to study how auditable machine-learning
  systems can support financial decisions under data, compliance, and deployment
  constraints.
- **Data science / applied ML:** This work motivated me to deepen my training in
  temporal validation, representation learning, uncertainty estimation, and
  reproducible machine-learning systems.
- **Quantitative finance / MFE:** This work motivated me to study more rigorous
  econometrics, asset-pricing data, and risk modelling before translating predictive
  evidence into investment decisions.

## Interview answer - approximately 60 seconds

I built the Financial 10-K Text Agent to answer a narrow question: does the language
in a 10-K help rank firms by future volatility? I created the full pipeline, from SEC
filing timestamps and section parsing to forward labels, rolling temporal splits,
text features, models, and audit reports. The main methodological rule was that
every feature had to be available at prediction time, so TF-IDF and SVD were fitted
only on each training window and I used a 20-day embargo around the forward label.
The preregistered Ridge model achieved a positive out-of-sample Rank IC of 0.2395,
but the portfolio test did not show tradable alpha. The most important lesson was
not the headline number; it was learning to separate prediction, statistical
uncertainty, and an economic trading claim.

## Claims to avoid

- "Published paper" or "peer-reviewed paper" - the manuscript is an SSRN working
  paper.
- "Profitable strategy" or "generated alpha" - the preregistered portfolio test did
  not establish tradable alpha.
- "Survivorship-free" or "institutional-grade data" - the public run uses a fixed
  panel and mixed public market-data sources.
- "The model predicts volatility accurately" - Rank IC supports ordering, not
  point-forecast accuracy.
- "Independent third-party validation" - the public artifacts are auditable, but
  external review or adoption has not been established.
