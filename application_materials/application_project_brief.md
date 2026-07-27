# Financial 10-K Text Agent

**Applicant:** Xihang Lin

**Positioning:** Financial NLP, quantitative research design, reproducible machine
learning

**Public portfolio:** https://www.filingfactor.tech/

**Repository:** https://github.com/uiclxh/financial-10k-text-agent

## Thirty-second project summary

I designed and built an auditable Python research pipeline to test whether SEC 10-K
disclosures contain out-of-sample information about firms' future 20-day realized
volatility. The system connects filing acceptance timestamps, section parsing,
forward labels, rolling train/validation/test splits, train-window-only text
features, model evaluation, and automated leakage and coverage audits.

The v4 public package covers 500 filings from a fixed 50-company panel and records
8,133 out-of-sample predictions. The preregistered combined-text Ridge specification
achieved a Rank IC of 0.2395 with a raw p-value of 0.00067. This supports positive
volatility-ranking evidence. The preregistered portfolio test did not establish
tradable alpha.

## What I built

- SEC filing ingestion with acceptance-time provenance and document hashes.
- Item-level parsing with section-quality flags and manual-review artifacts.
- Loughran-McDonald dictionary features and train-window-only TF-IDF/SVD features.
- Forward volatility and abnormal-return labels aligned to filing event dates.
- Rolling train/validation/test splits with a 20-trading-day embargo.
- Ridge and comparison-model evaluation with feature ablation and industry-neutral
  diagnostics.
- Clustered bootstrap inference, multiple-testing controls, coverage checks, model
  manifests, automated reports, tests, and CI.

## Evidence snapshot

| Evidence | Published value | Correct interpretation |
|---|---:|---|
| SEC 10-K filings | 500 | Fixed 50-company, 2016-2025 panel |
| OOS prediction records | 8,133 | Records across the v4 evaluation package |
| Preregistered primary Rank IC | 0.2395 | Positive volatility-ranking information |
| Raw primary p-value | 0.00067 | Reported before broader multiplicity context |
| Critical audit failures | 0 | No critical failures in the published audit |
| Disclosed scope warnings | 2 | Important data and inference limitations remain |

## Why this project is useful application evidence

The project demonstrates that I can move beyond a model demo and design a complete
empirical workflow: define a forward-looking target, enforce temporal separation,
prevent feature leakage, compare representations, evaluate uncertainty, publish
failure cases, and make results reproducible. It also shows financial judgement by
separating predictive ranking evidence from an unsupported trading claim.

## Boundary

This is an applied-grade public-source experiment rather than a formal
CRSP/WRDS-equivalent asset-pricing replication. The fixed panel is not
survivorship-free, market data use mixed FMP/Yahoo sources, and only four OOS split
clusters are available for split-level bootstrap inference. The SSRN manuscript is a
working paper and should not be described as a peer-reviewed publication.
