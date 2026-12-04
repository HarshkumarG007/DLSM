# Changelog

All notable milestones in the **Digital Lifestyle Spillover Model (DLSM)** research framework are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-04

### Added
- **Cross-Cohort Research Pipeline (`N = 24,500`):** End-to-end deterministic modeling across Dataset A (`N = 8,500`, bedtime screen telemetry & sleep debt) and Dataset B (`N = 16,000`, student AI & social media wellbeing) under strict zero-row-fusion isolation (`RULE-001`).
- **Domain Feature Engineering & Latent DLL:** Implemented `DatasetAFeatureEngineer`, `DatasetBFeatureEngineer`, and `LatentDLLExtractor` (PCA with Kaiser-Guttman criterion, Factor Analysis concordance $r > 0.98$, and 1,000-resample bootstrap cosine stability $\bar{s} = 1.0000$).
- **Behavioral Phenotyping & Ablation Validation:** Unsupervised K-Means phenotyping (Bootstrap $\text{ARI} > 0.98$), 4-tier 5-fold CV ablation benchmarking (`Exp A`–`Exp D`) with definitional leakage barrier for Dataset A classification, TreeExplainer SHAP attribution (`56.47%` relational share in Cohort B), and 5,000-resample bootstrap mediation analysis.
- **Interactive Streamlit Research Portal (`app/dashboard.py`):** 12-module web portal deployed on Streamlit Community Cloud (`https://dlsm-research.streamlit.app/`) including Optuna Pareto frontier exploration, 16-week longitudinal sleep-debt simulation, executive Markdown/HTML export, and Phase 39 Page 12 interactive tier selector, side-by-side SHAP/estimator radar charts, and Level 1 vs Level 2 audit.
- **FastAPI Microservice & Batch CLI:** Production REST API (`src/dlsm/api/app.py`) with Pydantic v2 schema bounds, optional `X-API-Key` enforcement, sliding-window rate limiting, and `dlsm` CLI (`src/dlsm/cli.py`) for batch scoring and longitudinal simulations.
- **Security & Privacy Controls:**
  - `verify_artifact_checksum()`, `load_pickle()`, and `load_xgboost_json()` enforcing SHA-256 verification against `artifacts/models/checksums.json`.
  - Native JSON XGBoost inference (`xgb_fatigue_model_dataset_a.json`, `xgb_mental_health_model_dataset_b.json`) in API and CLI, eliminating pickle deserialization for tree models.
  - $k$-anonymity generalization engine (`src/dlsm/privacy/anonymize.py`, $k = 190 \ge 5$) and calibrated $(\epsilon, \delta)$-differential privacy engine (`src/dlsm/privacy/differential_privacy.py`).
  - Non-root Docker execution (`USER dlsm`, UID 1001), `.dockerignore`, least-privilege GitHub Actions permissions (`contents: read`), and hash-pinned `requirements.lock`.
- **Academic Preprint, Ethics & Citation Infrastructure:**
  - Full journal manuscript (`docs/JOURNAL_ARTICLE.md`), two-column LaTeX manuscript (`docs/latex/manuscript.tex`), self-contained Overleaf/preprint archive (`docs/latex/dlsm_preprint_package.zip`), and automated GitHub Actions LaTeX PDF compilation (`.github/workflows/manuscript.yml`).
  - Preprint submission dossier (`docs/latex/PREPRINT_SUBMISSION_METADATA.md`), cross-cohort analogy note (`docs/CROSS_DATASET_ANALOGY.md`), validation notebook (`notebooks/09_ablation_validation.ipynb`), formal IRB/ethics protocol (`docs/ETHICS_IRB_PROTOCOL.md`), `SECURITY.md`, and `CITATION.cff`.
- **Automated Quality & Security Assurance:** 34 automated unit and security regression tests passing across `tests/unit/` and `tests/security/`.

### Changed
- Eliminated Dataset A sleep-debt definitional leakage by excluding nocturnal sleep metrics from classification feature sets (`RULE-014`).
- Added explicit Cohort B target outcome disclosure clarifying `Mental_Health_Score` as the empirical supervised target.
- Removed redundant root-level cleartext CSV (`AI_SocialMedia_Student_Dataset.csv`).
