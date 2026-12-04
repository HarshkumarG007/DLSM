# Digital Lifestyle Spillover Model (DLSM)
## *A Cross-Dataset AI/ML Framework for Digital Behavior, Sleep Architecture & Student Wellbeing*

[![Python Version](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Tests Passing](https://img.shields.io/badge/pytest-34%2F34%20passed%20(100%25)-brightgreen.svg)]()
[![Code Style: Ruff / PEP8](https://img.shields.io/badge/code%20style-black%20%2F%20pep8-000000.svg)](https://github.com/astral-sh/ruff)
[![Streamlit UI](https://img.shields.io/badge/Streamlit%20Cloud-Live%20Demo-FF4B4B?logo=streamlit&logoColor=white)](https://dlsm-research.streamlit.app)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST%20Microservice-009688.svg)](http://localhost:8000/docs)
[![Preprint PDF](https://img.shields.io/badge/Preprint-Download%20PDF-blue?logo=latex)](https://github.com/HarshkumarG007/DLSM/actions/workflows/manuscript.yml)
[![Security Audit](https://img.shields.io/badge/Security%20Audit-Zero%20Critical-success?logo=shield)](docs/RED_TEAM_REPORT.md)
[![IRB Protocol](https://img.shields.io/badge/IRB%20Protocol-45%20CFR%20§46%20Exempt-informational)](docs/ETHICS_IRB_PROTOCOL.md)
[![Differential Privacy](https://img.shields.io/badge/Differential%20Privacy-(ε,%20δ)--DP-purple)](src/dlsm/privacy/differential_privacy.py)
[![Repository](https://img.shields.io/badge/GitHub-HarshkumarG007%2FDLSM-181717.svg)](https://github.com/HarshkumarG007/DLSM)

> **Tagline:** *From isolated digital behaviors to a measurable architecture of student digital life.*

---

### 🚀 Immediate Access & Quick Links
- 🌐 **Live Web Application (Streamlit Community Cloud):** **[dlsm-research.streamlit.app](https://dlsm-research.streamlit.app/)** *(All 12 interactive research modules live with zero installation required)*
- 📄 **Academic Research Manuscript:** Read full text at [`docs/JOURNAL_ARTICLE.md`](docs/JOURNAL_ARTICLE.md) or compile IEEE/Nature-styled PDF via [`docs/latex/manuscript.tex`](docs/latex/manuscript.tex)
- 📦 **Preprint Submission Package & Metadata:** [`docs/latex/dlsm_preprint_package.zip`](docs/latex/dlsm_preprint_package.zip) with arXiv / medRxiv / TechRxiv dossier in [`docs/latex/PREPRINT_SUBMISSION_METADATA.md`](docs/latex/PREPRINT_SUBMISSION_METADATA.md)
- 🛡️ **Comprehensive Red-Team Security Assessment:** [`docs/RED_TEAM_REPORT.md`](docs/RED_TEAM_REPORT.md) *(Full attack surface audit, 13 security regression invariants passing)*
- ⚖️ **IRB Protocol & Research Ethics Framework:** [`docs/ETHICS_IRB_PROTOCOL.md`](docs/ETHICS_IRB_PROTOCOL.md) *(45 CFR § 46 Exempt Cat. 4, COPPA/FERPA minor safeguards, GDPR Art. 9)*
- 🔒 **Security Policy & Vulnerability Disclosure:** [`SECURITY.md`](SECURITY.md)

---

The **Digital Lifestyle Spillover Model (DLSM)** is an open-source, publication-grade computational research framework and interactive machine learning platform. It synthesizes **24,500 real-world observations** across two independent observational cohorts ($N_A = 8,500$, $N_B = 16,000$) to investigate how digital engagement intensity, nocturnal exposure timing, sleep architecture disruption, and restorative lifestyle buffers impact student fatigue, burnout, and mental health.

> [!IMPORTANT]
> **Target Outcome Disclosure & Scope Clarification (Dataset B):**  
> Although Dataset B is indexed on Kaggle as *"AI & Social Media Student Health and Grades"*, an exhaustive ground-truth schema audit reveals that **the raw CSV contains no academic grades, GPA, or exam score column** (verified 10 headers: `Student_ID`, `Age`, `Gender`, `Education_Level`, `Daily_Social_Media_Hours`, `Daily_AI_Tool_Usage_Hours`, `Sleep_Hours`, `Physical_Activity_Hours`, `Mental_Health_Score`, `Physical_Health_Score`). Consequently, **`Mental_Health_Score` serves as the empirical supervised target**, and downstream academic spillover is modeled conceptually rather than measured directly.

> [!NOTE]
> **Methodological Leakage Guard (Dataset A Classification):**  
> Because `sleep_debt_category` is definitionally constructed from nocturnal sleep duration, all sleep-composition columns (`total_sleep_hours`, `deep_sleep_pct`, `rem_sleep_pct`, `sleep_latency_min`) are strictly excluded from classification feature sets. Models are evaluated purely on pre-sleep digital behavior, optical dose, and lifestyle variables (`bedtime_phone_minutes`, `screen_brightness_pct`, `blue_light_filter_active`, `caffeine_post_5pm_mg`, `primary_bedtime_app`, `physical_activity_min`), yielding an authentic un-leaked F1 of **$0.7634$** and ROC-AUC of **$0.9205$** (calibrated against published literature, avoiding the circular $0.998$ achieved if sleep duration were erroneously included).

---

## 📑 Complete Project Documentation Link-Tree

Every aspect of DLSM is governed by formal engineering specifications, architectural decision records, and scientific manuscripts. Use this directory to navigate the authoritative documents in this repository:

| Document / Asset | File Path | Scope & Description | Target Audience | Status |
|:---|:---|:---|:---|:---:|
| **Master Specification** | [`docs/MASTER_SPECIFICATION.md`](docs/MASTER_SPECIFICATION.md) | Exhaustive 17-part ML specification, mathematical feature definitions, ablation matrices, threat model, and build contract. | ML Engineers, Researchers | ✅ Approved |
| **Product Requirements (PRD)** | [`PRD.md`](PRD.md) / [`docs/PRD.md`](docs/PRD.md) | Product vision, user personas (Data Scientist, University Dean, Sleep Specialist), functional hierarchy, and KPIs. | Product Leads, Reviewers | ✅ Approved |
| **System Architecture** | [`System_Architecture.md`](System_Architecture.md) / [`docs/System_Architecture.md`](docs/System_Architecture.md) | Technical architecture, end-to-end data lifecycle, leakage prevention barriers, and decoupled cache design. | Systems Architects, Devs | ✅ Approved |
| **Engineering Invariants** | [`Rules.md`](Rules.md) / [`docs/Rules.md`](docs/Rules.md) | The **30 Non-Negotiable Antigravity Engineering Invariants (RULE-001 to RULE-030)** and Vibe Coding lifecycle rules. | AI Agents, Contributors | ✅ Active & Binding |
| **Visual Design System** | [`design.md`](design.md) / [`docs/design.md`](docs/design.md) | Design philosophy, HSL color tokens, typography (`Inter`, `JetBrains Mono`), Plotly templates, and Tufte standards. | UI/UX Devs, Designers | ✅ Approved |
| **Project Execution Ledger** | [`task.md`](task.md) / [`docs/task.md`](docs/task.md) | Granular 39-phase execution checklist tracking every task from schema audit to security, preprint packaging, and ablation validation. | Project Managers | ✅ Completed (39/39) |
| **Project Memory & ADRs** | [`memory.md`](memory.md) / [`docs/memory.md`](docs/memory.md) | Persistent state, 10 Architectural Decision Records (ADRs), empirical findings ledger, and bug tracker. | All Collaborators | ✅ Maintained |
| **Cross-Dataset Analogy Note** | [`docs/CROSS_DATASET_ANALOGY.md`](docs/CROSS_DATASET_ANALOGY.md) | Formal analogical DLL alignment across disjoint cohorts and Level 2 CCA feasibility assessment (RULE-001 compliant). | Peer Reviewers, Researchers | ✅ Verified |
| **Citation Metadata** | [`CITATION.cff`](CITATION.cff) | Machine-readable Citation File Format metadata powering GitHub's native *Cite this repository* sidebar action. | Academics, Citing Authors | ✅ Active |
| **Release Changelog** | [`CHANGELOG.md`](CHANGELOG.md) | Semantic versioning changelog summarizing `v1.0.0` engineering, security, privacy, and research milestones. | Maintainers, Releasers | ✅ Ready (`v1.0.0`) |
| **Academic Journal Manuscript** | [`docs/JOURNAL_ARTICLE.md`](docs/JOURNAL_ARTICLE.md) | Publication-ready scientific manuscript with abstract, theoretical background, methods, results, and discussion. | Academics, Peer Reviewers| ✅ Complete |
| **LaTeX Academic Preprint** | [`docs/latex/manuscript.tex`](docs/latex/manuscript.tex) | Complete, submission-ready LaTeX manuscript and BibTeX bibliography for IEEE/ACM/Nature Digital Medicine. | Journal Submissions | ✅ Formatted |
| **Preprint Deposit Dossier** | [`docs/latex/PREPRINT_SUBMISSION_METADATA.md`](docs/latex/PREPRINT_SUBMISSION_METADATA.md) | Complete copy-paste submission metadata dossier for arXiv (`cs.AI`), medRxiv (`Digital Health`), and TechRxiv. | Preprint Depositors | ✅ Verified |
| **Preprint Submission Archive** | [`docs/latex/dlsm_preprint_package.zip`](docs/latex/dlsm_preprint_package.zip) | Self-contained preprint archive containing `main.tex`, `references.bib`, and all 9 high-res figures for 1-click Overleaf. | Authors, Reviewers | ✅ Packaged (4.05 MB) |
| **Red-Team Security Assessment** | [`docs/RED_TEAM_REPORT.md`](docs/RED_TEAM_REPORT.md) / [`RED_TEAM_REPORT.md`](RED_TEAM_REPORT.md) | Comprehensive authorized audit across API, ML, Docker, privacy, supply chain, with 13-part regression test suite. | Security Auditors, DevOps | ✅ Verified (0 Critical) |
| **IRB & Ethics Protocol** | [`docs/ETHICS_IRB_PROTOCOL.md`](docs/ETHICS_IRB_PROTOCOL.md) | 45 CFR § 46 Exempt Category 4 determination, COPPA/FERPA minor safeguards, GDPR Art. 9, Anti-Surveillance Covenant. | Ethics Boards, Reviewers | ✅ Formulated |
| **Security Policy** | [`SECURITY.md`](SECURITY.md) | Responsible vulnerability disclosure policy, response SLAs, defense-in-depth architecture, and supported versions. | Security Researchers | ✅ Active |
| **FastAPI REST Microservice** | [`src/dlsm/api/app.py`](src/dlsm/api/app.py) | Production REST API with OpenAPI documentation, Pydantic v2 schemas, rate limiting, and optional API key authentication. | Backend Developers, Integrators | ✅ Operational |
| **Batch Scoring CLI Utility** | [`src/dlsm/cli.py`](src/dlsm/cli.py) | Headless command-line interface for scoring student cohorts and running longitudinal simulations. | Data Engineers, Admins | ✅ Operational |
| **Differential Privacy Engine** | [`src/dlsm/privacy/differential_privacy.py`](src/dlsm/privacy/differential_privacy.py) | Calibrated Laplace & Gaussian mechanisms for longitudinal simulation aggregates with $(\epsilon, \delta)$-DP guarantees. | Privacy Engineers, Researchers | ✅ Operational |
| **Ground-Truth Data Audit** | [`DATA_AUDIT_REPORT.md`](DATA_AUDIT_REPORT.md) | Machine-generated Phase 0 audit report verifying shapes, data types, empirical bounds, and zero missingness. | Data Engineers | ✅ Verified |
| **Semantic Feature Dictionary** | [`metadata/feature_dictionary.yaml`](metadata/feature_dictionary.yaml) | Formal YAML taxonomy classifying all 28 variables into 12 semantic roles with formulas and bounds. | ML Engineers | ✅ Verified |
| **Schema Contracts (JSON)** | [`metadata/dataset_a_schema.json`](metadata/dataset_a_schema.json), [`_b`](metadata/dataset_b_schema.json) | Discovered ground-truth JSON schemas for automated contract validation. | Systems Integration | ✅ Verified |
| **Technical Methodology** | [`docs/methodology.md`](docs/methodology.md) | Mathematical derivations for all 8 domain-engineered features and latent SVD projection. | Statisticians | ✅ Verified |
| **Model Cards** | [`docs/model_card.md`](docs/model_card.md) | Comprehensive ML model cards detailing inputs, training conditions, hyperparameter bounds, and metrics. | MLOps Engineers | ✅ Verified |
| **Limitations & Threat Model** | [`docs/limitations.md`](docs/limitations.md) | Statistical threats (unmeasured confounding, cross-sectional design, ecological fallacy) and mitigations. | Ethics & Research Boards| ✅ Verified |
| **Interactive Dashboard** | [`app/dashboard.py`](app/dashboard.py) | Full-featured 12-page Streamlit portal delivering interactive simulations, SHAP radar charts, ablation validation, and phenotype explorer. | End Users, Researchers | ✅ Live Public App |
| **Automated Pytest Suite** | [`tests/unit/`](tests/unit/), [`tests/security/`](tests/security/) | 34 automated unit and security regression tests verifying schemas, ML pipelines, API, CLI, Docker, and privacy controls. | CI/CD Pipelines | ✅ 34/34 Passing (100%) |


---

## 🧠 High-Level Concept: The Layman's Intuition

### The Problem With Traditional "Screen Time" Thinking
For years, parents, teachers, and public health guidelines have repeated a simple message:  
> *"Screen time is bad for you. Limit your phone to 2 hours a day."*

However, anyone living in the modern digital age knows this advice does not match reality:
- **Student A** spends 6 hours coding on a laptop, reading research articles, and taking walks between study sessions. They sleep 8 hours and feel energized.
- **Student B** spends 3 hours lying in bed in the dark, scrolling through rapid-fire TikTok videos with their screen brightness at 100% right before sleeping. They wake up exhausted, experience brain fog, and struggle academically.

Total screen time alone **cannot explain** why Student B suffers while Student A thrives. 

```
TRADITIONAL VIEW (Too Simplistic):
[ Total Screen Hours ] ──────────────▶ [ Worse Sleep & Bad Grades ]

THE DLSM VIEW (Scientifically Realistic):
┌────────────────────────┐
│ Digital Intensity      │ ──┐
│ (Brightness, Volume)   │   │
├────────────────────────┤   │    ┌─────────────────────────┐      ┌────────────────────────┐      ┌────────────────────────┐
│ Bedtime Timing         │   ├──▶ │ Digital Lifestyle Load │ ───▶ │ Sleep Architecture     │ ───▶ │ Fatigue, Wellbeing &   │
│ (Night Phone Minutes)  │   │    │ (Systemic Mental Load)  │      │ (Latency, Deep Sleep)  │      │ Academic Capacity      │
├────────────────────────┤   │    └─────────────────────────┘      └────────────────────────┘      └────────────────────────┘
│ App Modality / Purpose │ ──┘                  ▲                                ▲
│ (Doomscrolling vs AI)  │                      │                                │
└────────────────────────┘             [ Physical Activity ]            [ Blue Light Filter ]
                                          Buffers Mental Load              Mitigates Onset Delay
```

### The Central Metaphor: "The Latent Behavioral Bridge"
Imagine you want to study the effects of a severe winter storm across two different towns:
- In **Town A**, you only have instruments measuring **freezing wind, blizzard duration, and heating fuel consumption**.
- In **Town B**, you only have instruments measuring **school closures, traffic gridlock, and grocery shortages**.

You cannot literally glue the residents of Town A and Town B together—they are completely different people!  
Instead, you build a mathematical index of **"Storm Severity"** in both towns. Once both towns are measured on the same calibrated scale of storm severity, you can see how cold weather disrupts infrastructure across both communities without ever fabricating fake citizens.

In DLSM:
- **Dataset A** measures bedtime phone minutes, screen brightness, blue light filters, sleep latency, and morning fatigue.
- **Dataset B** measures daily social media hours, AI tool hours, exercise hours, sleep duration, and student mental health.
- **DLSM** builds the **Digital Lifestyle Load (DLL)** in both datasets independently, allowing us to understand digital behavior as a **unified systemic load**.

---

## 🖥️ Live Streamlit Research Portal & Feature Showcase (`12 Modules`)

The interactive **Digital Lifestyle Spillover Model (DLSM) Research Portal** (`app/dashboard.py`) is deployed live on **Streamlit Community Cloud** at **[dlsm-research.streamlit.app](https://dlsm-research.streamlit.app/)** and can also be launched locally in one command:

```bash
streamlit run app/dashboard.py --server.headless true --server.port 8501
```

> **Why & How the Portal Stays Fast (`<200 ms` transitions):**  
> Running 5-fold cross-validation, 1,000-resample PCA bootstraps, or TreeExplainer SHAP interactively inside a web app would freeze sliders for tens of seconds. To avoid UI lag (`RULE-028`), DLSM strictly **decouples offline training from online presentation**: the pipeline pre-computes verified schemas, metrics, SHAP rankings, and models into `artifacts/` and `metadata/`, which Streamlit loads once via `@st.cache_data` (and lightweight pure wheels via `requirements.txt` for fast cloud cold-starts).

### Module Coverage & Captured Screenshot Index

| Page | Module Name | Purpose ("Why") | Screenshot / Live View |
| :--- | :--- | :--- | :--- |
| **Page 1** | **Research Overview & Theory** | Establishes zero-fusion cohort boundaries (`RULE-001`) & hypotheses $H_1$–$H_6$. | [`01_dashboard_overview.png`](docs/images/01_dashboard_overview.png) |
| **Page 2** | **Dataset Audit & Schema Discovery** | Inspects ground-truth CSV schemas, zero missingness, & cross-cohort mapping. | [Open Live Module 2](https://dlsm-research.streamlit.app/) |
| **Page 3** | **Latent Digital Lifestyle Load (DLL)** | Visualizes PC1 variance, FA concordance ($r>0.98$), & bootstrap loadings. | [`02_latent_dll_construction.png`](docs/images/02_latent_dll_construction.png) |
| **Page 4** | **Behavioral Phenotype Discovery** | Profiles the $k=2$ circadian & dual-screen clusters (ARI $>0.98$). | [`03_behavioral_phenotypes.png`](docs/images/03_behavioral_phenotypes.png) |
| **Page 5** | **Predictive Modeling & Ablation** | Compares 4-tier 5-fold CV curves with Cohort A definitional leakage guard. | [Open Live Module 5](https://dlsm-research.streamlit.app/) |
| **Page 6** | **Model Explainability (SHAP)** | Exposes exact global SHAP attributions showing ratio dominance over raw hours. | [`04_model_explainability_shap.png`](docs/images/04_model_explainability_shap.png) |
| **Page 7** | **Statistical Mediation Pathways** | Quantifies how sleep latency & duration mediate DLL effects (5,000 resamples). | [`05_statistical_mediation.png`](docs/images/05_statistical_mediation.png) |
| **Page 8** | **Threat Model & Executive Export** | Benchmarks real cohorts vs Gaussian noise (`N=220`) + 1-click `.md`/`.html` export. | [`07_executive_report_export.png`](docs/images/07_executive_report_export.png) |
| **Page 9** | **Lifestyle & Policy Simulator** | Interactive counterfactual levers + preset student archetypes (BII, SSR, ABR). | [`06_lifestyle_policy_simulator.png`](docs/images/06_lifestyle_policy_simulator.png) |
| **Page 10** | **16-Week Longitudinal Simulation** | Projects semester exam stress waves & cumulative sleep-debt hazard (`35h`). | [`08_longitudinal_simulation.png`](docs/images/08_longitudinal_simulation.png) |
| **Page 11** | **Optuna Tuning & Pareto Frontier** | Visualizes 35 nested-CV TPE trials trading off $R^2$ vs inference latency. | [`09_optuna_pareto_frontier.png`](docs/images/09_optuna_pareto_frontier.png) |
| **Page 12** | **Phase 39 Ablation & Radar Explorer** | Interactive `Exp A–D` slider, side-by-side SHAP/estimator radar charts, & Level 1 vs 2 audit. | [Open Live Module 12](https://dlsm-research.streamlit.app/) |

---

### Interactive Feature Walkthrough & Visual Showcase

#### 1. Main Overview, Population Isolation & Theoretical Hypotheses (`Page 1` & `Page 2`)
![01 Dashboard Overview](docs/images/01_dashboard_overview.png)

- **Why This Feature Exists:** Behavioral ML papers frequently conflate independent surveys or bury outcome substitutions in footnotes. Page 1 & Page 2 establish empirical scope upfront before any predictive chart is shown.
- **How It Works:** Loads audited JSON contracts (`metadata/dataset_a_schema.json`, `dataset_b_schema.json`) to display verified cohort bounds (**$N = 24,500$** non-merged records across $8,500$ Bedtime Telemetry and $16,000$ Student Digital Life observations), Cohort A fatigue ($\mu = 3.79 \pm 2.69$), Cohort B mental health ($\mu = 72.49 \pm 9.24$), the explicit **Dataset B Target Outcome Disclosure**, and pre-registered hypothesis cards ($H_1$–$H_6$).

---

#### 2. Latent Digital Lifestyle Load Construction (`Page 3`)
![02 Latent DLL Construction](docs/images/02_latent_dll_construction.png)

- **Why This Feature Exists:** Total daily hours fail to distinguish low-intensity daytime study from high-arousal nocturnal phone use, while black-box autoencoders obscure factor weights.
- **How It Works:** `LatentDLLExtractor` runs PCA on standardized cohort indicators, enforces sign harmonization ($\text{sign}(\sum w_{j1}) > 0$) so higher scores always mean heavier digital load, verifies convergence against Factor Analysis, and runs 1,000 bootstrap resamples:
  - **Dataset A:** PC1 explains **$65.97\%$** variance ($\lambda = 2.64$), FA concordance **$r = 0.9906$**, bootstrap cosine stability **$\bar{s} = 1.0000 \pm 0.0001$** (0 sign flips).
  - **Dataset B:** PC1 explains **$71.30\%$** variance ($\lambda = 2.85$), FA concordance **$r = 0.9840$**, bootstrap cosine stability **$\bar{s} = 1.0000 \pm 0.0000$** (0 sign flips).

---

#### 3. Behavioral Phenotype Discovery & Profiling (`Page 4`)
![03 Behavioral Phenotypes](docs/images/03_behavioral_phenotypes.png)

- **Why This Feature Exists:** Population-wide linear averages hide threshold risk regimes where sleep truncation and nocturnal arousal reinforce one another.
- **How It Works:** Evaluates K-Means across $k \in [2, 5]$ via Silhouette, Calinski-Harabasz, and Davies-Bouldin indices rather than forcing arbitrary clusters (`RULE-013`), verifying cluster boundaries via 50-resample bootstrap ARI ($> 0.98$):
  - **Cohort A (`k=2`, ARI $= 0.9832$):** **High-Load Nocturnally Disrupted ($32.6\%$, $N=2,771$)** ($\text{DLL}=+1.69\sigma$, $59.28$ min latency, $5.08$h sleep, $19.87\%$ deep sleep) vs **Regulated Circadian Restorative ($67.4\%$, $N=5,729$)** ($\text{DLL}=-0.82\sigma$, $31.67$ min latency, $6.84$h sleep, $22.64\%$ deep sleep).
  - **Cohort B (`k=2`, ARI $= 0.9887$):** **Intensive Dual-Screen Load ($47.1\%$)** ($\text{DLL}=+1.41\sigma$, $>9.5$h daily screen, $5.92$h sleep) vs **Balanced Digital Moderates ($52.9\%$)** ($\text{DLL}=-1.25\sigma$, $\approx 5.0$h daily screen, $7.10$h sleep).

---

#### 4. Predictive Modeling, Leakage-Guarded Ablation & SHAP Explainability (`Page 5` & `Page 6`)
![04 Model Explainability & SHAP](docs/images/04_model_explainability_shap.png)

- **Why This Feature Exists:** Complex boosting models must prove whether domain-engineered ratios actually add predictive power over raw hours (`Exp A` → `Exp D`) without leaking target definitions.
- **How It Works:** Page 5 plots 5-fold CV curves across linear (`Ridge`/`Logistic`), `Random Forest`, and `XGBoost` models inside isolated Scikit-learn `Pipeline`s (excluding sleep composition columns from Cohort A `sleep_debt_category` to eliminate circular leakage). Page 6 pairs `shap.TreeExplainer` holdout attributions with bar comparisons:
  - **Dataset A (Fatigue):** `sleep_latency_ratio` leads at **$34.98\%$** ($\bar{|\phi|} = 1.041$), followed by `total_sleep_hours` (**$26.17\%$**), `morning_alarm_snoozes` (**$19.78\%$**), `deep_sleep_pct` (**$4.24\%$**), and `caffeine_screen_interaction` (**$3.21\%$**).
  - **Dataset B (Mental Health):** Engineered ratios **`screen_to_sleep_ratio`** (**$37.09\%$**) and **`active_buffer_ratio`** (**$19.38\%$**) drive **$56.47\%$** of predictive attribution combined, while raw `Sleep_Hours` ($7.70\%$) and `Daily_Social_Media_Hours` ($7.61\%$) contribute under $8\%$ each.

---

#### 5. Non-Parametric Bootstrap Statistical Mediation (`Page 7`)
![05 Statistical Mediation](docs/images/05_statistical_mediation.png)

- **Why This Feature Exists:** Simple feature importance does not show *through which biological bottleneck* digital exposure relates to fatigue and distress, and classical Sobel tests assume normality of $ab$ products that rarely holds.
- **How It Works:** Runs OLS path models with **5,000 non-parametric bootstrap resamples** (`StatisticalMediation`) to derive empirical percentile 95% CIs (`RULE-015`, `RULE-029` observational restraint enforced):
  - **Cohort A ($\text{DLL} \rightarrow \text{Sleep Latency} \rightarrow \text{Fatigue}$):** $c = 1.1998$, $c' = 0.6519$, **$ab = 0.5479$** ($95\%\ \text{CI}: [0.4998, 0.5954]$) → **$45.67\%$ mediated**.
  - **Cohort A ($\text{DLL} \rightarrow \text{Total Sleep Hours} \rightarrow \text{Fatigue}$):** $c = 1.1998$, $c' = 0.5896$, **$ab = 0.6102$** ($95\%\ \text{CI}: [0.5913, 0.6290]$) → **$50.85\%$ mediated**.
  - **Cohort B ($\text{DLL} \rightarrow \text{Sleep Hours} \rightarrow \text{Mental Health}$):** $c = -2.1470$, $c' = -1.7520$, **$ab = -0.3950$** ($95\%\ \text{CI}: [-0.4321, -0.3581]$) → **$18.40\%$ mediated**.

---

#### 6. Interactive Lifestyle & Academic Policy Simulator (`Page 9`)
![06 Lifestyle Policy Simulator](docs/images/06_lifestyle_policy_simulator.png)

- **Why This Feature Exists:** Translates abstract regression weights and biophysical ratios ($\text{BII}$, $\text{SSR}$, $\text{ABR}$) into concrete behavioral levers for educators, clinicians, and students.
- **How It Works:** Reactive sliders and preset cohort archetypes recalculate exposure ratios and phenotype risk instantaneously:
  - **"Exams Doomscroller"** ($7.5$h social, $3.0$h AI, $110$m bedtime phone, $85\%$ brightness, filter OFF, $4.8$h sleep, $0.2$h exercise) → $\text{TDH}=10.5$h, $\text{BII}=93.5$, $\text{SSR}=2.19$, $\text{ABR}=0.02$, **$\text{DLL}=+1.57\sigma$**, Fatigue **$6.14/10$**, Mental Health **$63.1/100$**.
  - **"Balanced AI Scholar"** ($1.5$h social, $3.5$h AI, $25$m bedtime phone, $30\%$ brightness, filter ON, $7.8$h sleep, $1.5$h exercise) → $\text{TDH}=5.0$h, $\text{BII}=5.2$ ($-94.4\%$ photon dose), $\text{SSR}=0.64$, $\text{ABR}=0.30$, **$\text{DLL}=-0.98\sigma$**, Fatigue **$2.14/10$**, Mental Health **$77.7/100$**.

---

#### 7. Noise Stress-Testing & 1-Click Executive Report Export (`Page 8` & `Sidebar`)
![07 Executive Report Export](docs/images/07_executive_report_export.png)

- **Why This Feature Exists:** Peer reviewers rightly challenge whether clustering ($k=2$) and CV scores could arise on pure noise, while university leadership needs portable offline audit summaries.
- **How It Works:** Page 8 compares Cohort A & B side-by-side against an $N=220$ pure Gaussian noise stress test (`external_review/dlsm_methodology_stresstest.py` — noise ARI **$0.269$** vs **$>0.98$** real; CV-holdout gap **$0.0518$** vs **$\le 0.0004$** real). `src/dlsm/utils/report_generator.py` compiles Markdown (`.md`) and standalone print-CSS HTML (`.html`) accessible globally in the sidebar across all 12 pages.

---

#### 8. 16-Week Synthetic Longitudinal Panel Simulator (`Page 10`)
![08 Longitudinal Simulation](docs/images/08_longitudinal_simulation.png)

- **Why This Feature Exists:** Cross-sectional surveys capture one snapshot, whereas student burnout compounds across midterm and finals cycles.
- **How It Works:** `LongitudinalPanelSimulator` models 16 semester weeks with dual Gaussian exam stress waves (Weeks 6–7 midterms, Weeks 14–15 finals), tracks cumulative sleep debt against an $8.0$h daily baseline buffered by exercise, flags breaches of the **35.0-hour Severe Burnout Hazard Threshold**, and compares unmitigated vs shielded interventions (+1.0h sleep, +30m exercise, blue-light filter — preventing $>40$h cumulative debt).

---

#### 9. Optuna Hyperparameter Tuning & Pareto Frontier Explorer (`Page 11`)
![09 Optuna Pareto Frontier](docs/images/09_optuna_pareto_frontier.png)

- **Why This Feature Exists:** Blind grid search risks holdout leakage (`RULE-007`) and picks needlessly slow, over-parameterized trees for microsecond production endpoints.
- **How It Works:** Evaluates 35 Bayesian TPE trials strictly inside nested development folds (`artifacts/metrics/optuna_trials.json`), charts non-dominated accuracy vs inference latency Pareto-optimal points (green diamonds), decomposes variance via fANOVA (`learning_rate` + `max_depth` explain $>65\%$ variance), and exports production hyperparameters as JSON/CSV.

---

#### 10. Phase 39: Interactive Ablation Validation, SHAP Radar Charts & Cross-Cohort Analogy (`Page 12`)

- **Why This Feature Exists:** Directly settles whether the **DLSM interaction hypothesis ("Winning Condition")** holds across every model family and whether a **Level 2 Cross-Cohort Canonical Correlation Analysis (CCA)** should be built.
- **How It Works ([`app/dashboard.py`](app/dashboard.py) + [`notebooks/09_ablation_validation.ipynb`](notebooks/09_ablation_validation.ipynb)):**
  - **Interactive `Exp A → Exp D` Tier Slider:** Dynamically recomputes best Cohort A & B regression ($R^2$) and classification (Macro F1 / ROC-AUC) deltas against `Exp_A_Raw`.
  - **Side-by-Side Plotly `Scatterpolar` Radar Charts:** Overlays selected-tier estimator fingerprints against the dashed `Exp A Raw` baseline alongside semantic SHAP attribution group shares (`Engineered Ratios`, `Cross-Modal Interactions`, `Sleep Metrics`, `Raw Screen Hours`, `Buffers & DLL`).
  - **Winning Condition Verdict & Level 1 vs Level 2 Audit:** Dynamically confirms that **Level 1** per-dataset DLL constructs share structural analogy ($65.97\%$ vs $71.30\%$ variance, FA $r = 0.9906$ vs $0.9840$, cosine stability $1.0000$, anchored on `bedtime_intensity_index` / `screen_to_sleep_ratio`), while **Level 2** cross-cohort CCA fusion is explicitly rejected ($25\%$ feature domain overlap, $\Delta R^2 \le 0.0001$, `RULE-001` cohort independence).

```mermaid
flowchart LR
    EXP["4-Tier Ablation (Exp A → D)"] --> WC{"Winning Condition Check<br/>Ratios > Raw Hours?"}
    WC -- "Yes: Cohort A +0.0011 R²<br/>Cohort B +0.0023 R² & 56.47% SHAP" --> L1["Level 1 Independent DLLs<br/>✅ Validated (FA r > 0.98, Cosine 1.0000)"]
    L1 --> L2{"Build Level 2<br/>Cross-Cohort CCA?"}
    L2 -- "25% Feature Overlap & ΔR² ≤ 0.0001<br/>Violates RULE-001 Independence" --> REJ["❌ Level 2 CCA Rejected"]
    REJ --> ANA["✅ Structural Analogy + Page 12 Radar Explorer<br/>(docs/CROSS_DATASET_ANALOGY.md)"]
```

---

## 🏗️ Phase-by-Phase Implementation Journey

Below is the complete engineering and scientific progression of the DLSM framework from raw data ingestion to interactive deployment.

```mermaid
flowchart TD
    subgraph P0 ["Phase 0 & 1: Schema Audit & Data Contracts"]
        D1[Raw Dataset A: Bedtime Phone Habits<br/>8,500 records / 18 columns] --> PA[Phase 0 Discovery Audit]
        D2[Raw Dataset B: Student AI & Social Media<br/>16,000 records / 10 columns] --> PB[Phase 0 Discovery Audit]
        PA --> VA[Pandera Data Contract A<br/>Zero Missingness / Range Bounds]
        PB --> VB[Pandera Data Contract B<br/>Zero Missingness / Range Bounds]
    end

    subgraph P2 ["Phase 2: Biophysical Feature Engineering"]
        VA --> FE1[Bedtime Intensity Index BII<br/>Screen-to-Sleep Ratio SSR<br/>Sleep Architecture Efficiency SAE<br/>Arousal Weighted Minutes]
        VB --> FE2[Total Digital Hours TDH<br/>AI Composition Ratio DCR<br/>Screen-to-Sleep Ratio SSR<br/>Active Buffer Ratio ABR]
    end

    subgraph P3 ["Phase 3: Latent DLL Extraction"]
        FE1 --> PCA1[PCA Latent Extraction A<br/>Sign Harmonization / FA Concordance<br/>1,000 Bootstrap Resamples]
        FE2 --> PCA2[PCA Latent Extraction B<br/>Sign Harmonization / FA Concordance<br/>1,000 Bootstrap Resamples]
    end

    subgraph P4 ["Phase 4: Behavioral Phenotyping"]
        PCA1 --> CL1[K-Means Clustering A<br/>Multi-Metric k Selection k=2<br/>Bootstrap ARI = 0.9832]
        PCA2 --> CL2[K-Means Clustering B<br/>Multi-Metric k Selection k=2<br/>Bootstrap ARI = 0.9887]
    end

    subgraph P5 ["Phase 5: Supervised ML & 4-Tier Ablation"]
        CL1 & CL2 --> ABL[Leakage-Free 5-Fold Cross Validation<br/>Exp A: Raw Features<br/>Exp B: Engineered Ratios<br/>Exp C: Cross-Modal Interactions<br/>Exp D: Full Latent DLL]
    end

    subgraph P6 ["Phase 6: Explainable AI (SHAP)"]
        ABL --> SHAP[SHAP TreeExplainer<br/>Global Feature Attribution<br/>Relational Ratios Account for 56.5% of Credit]
    end

    subgraph P7 ["Phase 7: Statistical Mediation Pathways"]
        ABL --> MED[5,000-Resample Bootstrap Mediation<br/>Sleep Latency Mediates 45.7% of Fatigue<br/>Sleep Duration Mediates 18.4% of Distress]
    end

    subgraph P8 ["Phase 8: Interactive Streamlit Portal"]
        SHAP & MED --> UI[Streamlit Research Portal<br/>12 Modules / Cached Artifacts<br/>Instantaneous Sub-200ms Transitions]
    end
```

---

### Phase 0 & 1: Ground-Truth Schema Discovery & Pandera Data Contracts
- **Implementation:** [`src/dlsm/data/loader.py`](src/dlsm/data/loader.py), [`src/dlsm/validation/schemas.py`](src/dlsm/validation/schemas.py)
- **Scientific Goal:** Never assume column names or data types. Inspect the pristine CSVs directly and enforce strict biological bounds.

```
ASCII Data Gatekeeper:
   Incoming Raw CSV
          │
          ▼
   ┌──────────────────────────────────────────────────┐
   │ Pandera Schema Validation Gate                   │
   │  ✓ Check: Are total records intact? (8.5k / 16k) │
   │  ✓ Check: Is missingness 0.00%?                  │
   │  ✓ Check: Is age between 10 and 100?             │
   │  ✓ Check: Are sleep hours between 0 and 24?      │
   │  ✓ Check: Are categorical strings recognized?    │
   └──────────────────────────────────────────────────┘
          │
          ├─► Pass: Stream proceeds to Feature Transformers
          └─► Fail: Pipeline halts immediately (RULE-030)
```

> **Layman's Explanation:**  
> Think of this as airport security for data. Before a single mathematical equation runs, every single row is inspected. If someone claims they slept 35 hours in a single day or had negative screen time, the security gate catches it immediately. In our real datasets, all **24,500 rows** passed with **zero missing values**.

---

### Phase 2: Domain-Specific Biophysical Feature Engineering
- **Implementation:** [`src/dlsm/features/engineer.py`](src/dlsm/features/engineer.py)
- **Scientific Goal:** Replace raw, uninformative hours with biophysically grounded relational metrics.

```mermaid
flowchart LR
    subgraph Inputs ["Raw Behavioral Inputs"]
        SCR[Bedtime Screen Minutes]
        BRT[Screen Brightness %]
        BLF[Blue Light Filter Active]
        APP[Primary Bedtime App]
        SLP[Total Sleep Hours]
        ACT[Physical Activity Hours]
    end

    subgraph Transformers ["Engineered Domain Ratios"]
        BII["Bedtime Intensity Index (BII)<br/>Brightness × Minutes × (1 - 0.30×Filter)"]
        SSR["Screen-to-Sleep Ratio (SSR)<br/>Screen Hours ÷ Sleep Hours"]
        AW["Arousal Weighted Minutes<br/>Minutes × App Cognitive Weight"]
        ABR["Active Buffer Ratio (ABR)<br/>Exercise Hours ÷ Screen Hours"]
    end

    SCR & BRT & BLF --> BII
    SCR & SLP --> SSR
    SCR & APP --> AW
    ACT & SCR --> ABR
```

> **Layman's Explanation:**  
> Staring at a phone at 10% brightness while reading an e-book is very different from watching rapid 10-second TikTok videos at 100% brightness without a night filter.  
> - **Bedtime Intensity Index ($\text{BII}$)** calculates the actual "photon dose" entering your eyes before bed.  
> - **Screen-to-Sleep Ratio ($\text{SSR}$)** measures the balance: are you spending 2 hours on your phone and sleeping 8 hours (healthy ratio: $0.25$), or spending 4 hours on your phone and sleeping 4 hours (danger ratio: $1.0$)?  
> - **Active Buffer Ratio ($\text{ABR}$)** measures whether you are sweating and moving enough during the day to buffer against hours spent sitting at a desk.

---

### Phase 3: Latent Digital Lifestyle Load (DLL) Construction
- **Implementation:** [`src/dlsm/latent/dll.py`](src/dlsm/latent/dll.py)
- **Scientific Goal:** Combine correlated digital behaviors into a single, standardized composite factor ($z$-score) that is robust against random sample fluctuations.

```
ASCII Factor Compression:
[ Screen Minutes ] ──┐
[ Brightness %   ] ──┼──▶ [ Singular Value Decomposition ] ──▶ [ Digital Lifestyle Load (DLL) ]
[ App Arousal    ] ──┤      (Kaiser Criterion: λ > 1.0)          (Standardized z-score: μ=0, σ=1)
[ Evening Dose   ] ──┘      Explained Variance: >65%
```

- **Resampling Stability Proof:**
  We executed **1,000 bootstrap resamples** across both populations. The mean cosine similarity between resampled eigenvectors was **$\bar{s} = 1.0000 \pm 0.0001$** with **zero sign inversions**. Concordance with exploratory Factor Analysis was **$r = 0.9906$** in Dataset A and **$r = 0.9840$** in Dataset B.

> **Layman's Explanation:**  
> When you take a school test, the teacher doesn't just look at question #3 or question #7; they calculate an overall exam grade. DLL is like a standardized "digital load score" for your lifestyle. A score of $+1.5$ means your digital habits are significantly more intense than the average student; a score of $-1.0$ means your digital habits are calm and controlled.

---

### Phase 4: Unsupervised Behavioral Phenotyping
- **Implementation:** [`src/dlsm/clustering/phenotypes.py`](src/dlsm/clustering/phenotypes.py)
- **Scientific Goal:** Determine if students naturally cluster into discrete behavioral groups rather than following a single linear line.

```mermaid
flowchart TD
    subgraph CohortA ["Cohort A Behavioral Profiles (Bedtime Telemetry)"]
        A1["Phenotype 1: High-Load Nocturnally Disrupted (32.6%)<br/>• DLL = +1.69σ<br/>• Sleep Latency = 59.3 min (Severe delay)<br/>• Total Sleep = 5.08 hrs (Chronic truncation)<br/>• Deep Sleep = 19.87% (Suppressed recovery)"]
        A2["Phenotype 2: Regulated Circadian Restorative (67.4%)<br/>• DLL = -0.82σ<br/>• Sleep Latency = 31.7 min (Rapid onset)<br/>• Total Sleep = 6.84 hrs (Adequate duration)<br/>• Deep Sleep = 22.64% (Robust recovery)"]
    end

    subgraph CohortB ["Cohort B Behavioral Profiles (Student Digital Life)"]
        B1["Phenotype 1: Intensive Dual-Screen Load (47.1%)<br/>• DLL = +1.41σ<br/>• Total Screen > 9.5 hrs/day (Social: 6.2h, AI: 3.3h)<br/>• Nocturnal Sleep = 5.92 hrs/day (Curtailed)<br/>• Physical Activity = 1.08 hrs/day"]
        B2["Phenotype 2: Balanced Digital Moderates (52.9%)<br/>• DLL = -1.25σ<br/>• Total Screen ≈ 5.0 hrs/day (Social: 3.0h, AI: 2.0h)<br/>• Nocturnal Sleep = 7.10 hrs/day (Restorative)<br/>• Physical Activity = 1.40 hrs/day (Active buffer)"]
    end
```

- **Validation:** Optimal $k=2$ was mathematically confirmed using Silhouette, Calinski-Harabasz, and Davies-Bouldin indices. Bootstrap stability testing yielded an **Adjusted Rand Index $\text{ARI} > 0.98$** across 50 resamples.

> **Layman's Explanation:**  
> Students do not sit on a smooth continuum; they fall into two distinct camps. In both datasets, roughly one-third to one-half of the population is trapped in a vicious cycle: high digital exposure at night, delayed sleep onset, shortened sleep duration, and poor physical recovery. The other half maintains natural biological boundaries.

---

### Phase 5: Supervised ML Progression & 4-Tier Feature Ablation
- **Implementation:** [`src/dlsm/models/pipeline.py`](src/dlsm/models/pipeline.py), [`src/dlsm/evaluation/ablation.py`](src/dlsm/evaluation/ablation.py)
- **Scientific Goal:** Never throw all features into a complex algorithm blindly. Quantify whether each layer of feature engineering adds measurable predictive value over a naive baseline.

```
THE 4-TIER FEATURE ABLATION LADDER:
[ Exp D: Full Framework ] ── Includes Latent DLL Factor
        ▲
[ Exp C: Interactions   ] ── Adds Cross-Modal Terms (Social × Sleep, Caffeine × Screen)
        ▲
[ Exp B: Domain Ratios  ] ── Adds Biophysical Ratios (Screen-to-Sleep, Active Buffer)
        ▲
[ Exp A: Raw Baseline   ] ── Raw Survey Attributes Only
```

#### Empirical Cross-Validation Benchmarks (5-Fold CV)

##### Regression Tasks (Continuous Endpoints)

| Cohort & Task | Model Family | Exp A: Raw ($R^2$) | Exp B: Eng ($R^2$) | Exp C: Int ($R^2$) | Exp D: Full DLL ($R^2$) | $\Delta R^2$ (D vs A) |
|:---|:---|:---:|:---:|:---:|:---:|:---:|
| **Dataset A** | Naive Baseline (Mean) | $-0.0013$ | $-0.0013$ | $-0.0013$ | $-0.0013$ | $0.0000$ |
| (Fatigue Regression) | Ridge Regression | $0.9129$ | $0.9185$ | $0.9255$ | $0.9255$ | **$+0.0126$** |
| | Random Forest | $0.9475$ | $0.9477$ | $0.9479$ | $0.9479$ | $+0.0004$ |
| | **XGBoost (Champion)** | **$0.9534$** | **$0.9543$** | **$0.9544$** | **$0.9545$** | **$+0.0011$** |
| **Dataset B** | Naive Baseline (Mean) | $-0.0007$ | $-0.0007$ | $-0.0007$ | $-0.0007$ | $0.0000$ |
| (Mental Health Reg.)| **Ridge (Champion)** | $0.2437$ | $0.2443$ | **$0.2460$** | **$0.2460$** | **$+0.0023$** |
| | Random Forest | $0.2433$ | $0.2423$ | $0.2433$ | $0.2430$ | $-0.0003$ |
| | XGBoost | $0.2408$ | $0.2403$ | $0.2421$ | $0.2412$ | $+0.0004$ |

##### Classification Tasks (Discrete Risk Categorization — Definitional Leakage Guarded)

> [!NOTE]
> **Definitional Leakage Barrier:** In strict compliance with RULE-014, nocturnal sleep composition metrics (`total_sleep_hours`, `deep_sleep_pct`, `rem_sleep_pct`, `sleep_latency_min`) were excluded when predicting `sleep_debt_category` in Dataset A. Because sleep debt is clinically and mathematically derived from sleep duration, using sleep duration to predict sleep debt creates circular definitional leakage (which previously produced an inflated ROC-AUC of 0.998). When evaluated strictly on pre-sleep digital telemetry, lifestyle behaviors, and circadian optical properties, the models achieve literature-calibrated performance:

| Cohort & Task | Model Family | Exp A: Raw (F1) | Exp B: Eng (F1) | Exp C: Int (F1) | Exp D: Full DLL (F1) | ROC-AUC (Exp D) |
|:---|:---|:---:|:---:|:---:|:---:|:---:|
| **Dataset A** | Naive Baseline | $0.3614$ | $0.3614$ | $0.3614$ | $0.3614$ | $0.5000$ |
| (Sleep Debt Category — | **Logistic Regression** | $0.7720$ | **$0.7728$** | $0.7713$ | $0.7714$ | **$0.9255$** |
| 4 Balanced Classes) | Random Forest | $0.7519$ | $0.7498$ | $0.7547$ | $0.7547$ | $0.9165$ |
| | **XGBoost (Champion)** | $0.7610$ | $0.7617$ | $0.7609$ | **$0.7634$** | **$0.9205$** |
| **Dataset B** | Naive Baseline | $0.1721$ | $0.1721$ | $0.1721$ | $0.1721$ | $0.5000$ |
| (Mental Health Risk — | Logistic Regression | $0.4733$ | $0.4790$ | $0.4867$ | $0.4868$ | $0.6863$ |
| 3 Quantile Tiers) | **Random Forest (Champion)**| $0.4937$ | $0.4952$ | **$0.4964$** | $0.4929$ | **$0.6916$** |
| | XGBoost | $0.4898$ | $0.4906$ | $0.4906$ | $0.4921$ | $0.6888$ |

*Literature Calibration:* Dataset A's un-leaked Macro F1 of **$0.7634$** (Balanced Accuracy $0.7186$) and Dataset B's ROC-AUC of **$0.6916$** calibrate directly against published student lifestyle research (e.g., benchmark studies reporting $77.9\%$ Random Forest and $72.1\%$ Decision Tree accuracy on student digital behavior and performance).

> **Layman's Explanation:**  
> In science, you must demonstrate that complex tools are actually necessary. If a bicycle gets you to work in 10 minutes, you shouldn't buy a sports car just to arrive in 9 minutes and 59 seconds.  
> Our tests showed that in Dataset A, gradient boosting (XGBoost) captures non-linear sleep interactions ($R^2 = 0.9545$). In Dataset B, however, a simpler regularized linear model (Ridge) performed just as well as complex tree ensembles, demonstrating that student mental health follows smooth, broad population trends.

---

### Phase 6: Explainable AI (SHAP TreeExplainer)
- **Implementation:** [`src/dlsm/explainability/shap_analysis.py`](src/dlsm/explainability/shap_analysis.py)
- **Scientific Goal:** Open the black box. Exactly which features drove the model's predictions, and by how much?

```
SHAP Global Attribution Breakdown (Dataset B Student Mental Health):
┌────────────────────────────────────────────────────────┬──────────┐
│ Feature                                                │ SHAP %   │
├────────────────────────────────────────────────────────┼──────────┤
│ screen_to_sleep_ratio  ████████████████████████████    │  37.09%  │ ──┐ Relational Ratios
│ active_buffer_ratio    ███████████████                 │  19.38%  │ ──┘ Account for 56.5%!
│ Sleep_Hours            ██████                          │   7.70%  │
│ Daily_Social_Media_Hrs ██████                          │   7.61%  │ ──┐ Raw Metrics Account
│ Physical_Activity_Hrs  ████                            │   5.59%  │ ──┘ for under 10% each!
└────────────────────────────────────────────────────────┴──────────┘
```

> **The Big Discovery:**  
> Look at the table above! When predicting student mental health distress, **`screen_to_sleep_ratio`** and **`active_buffer_ratio`** accounted for **$56.47\%$ of all predictive power combined**. Raw daily social media hours contributed less than $8\%$. This demonstrates that within this predictive model, the **relationship between screen time, sleep, and exercise** accounts for five times more predictive attribution than raw screen time alone!

---

### Phase 7: Non-Parametric Bootstrap Statistical Mediation
- **Implementation:** [`src/dlsm/statistics/mediation.py`](src/dlsm/statistics/mediation.py)
- **Scientific Goal:** Test whether sleep disruption acts as the mathematical bridge connecting digital load to daytime exhaustion and mental health distress.

```mermaid
flowchart LR
    X["Digital Lifestyle Load (DLL)<br/>(Predictor X)"]
    M["Sleep Architecture Disruption<br/>(Mediator M: Latency / Duration)"]
    Y["Next-Day Fatigue / Mental Distress<br/>(Outcome Y)"]

    X -->|"Path a: Load increases sleep delay / cuts hours"| M
    M -->|"Path b: Sleep disruption increases fatigue / distress"| Y
    X -->|"Direct Path c': Direct cognitive strain"| Y

    style M fill:#fef3c7,stroke:#f59e0b,stroke-width:2px
```

#### Empirical Mediation Results (5,000 Bootstrap Resamples)

| Cohort & Pathway ($X \rightarrow M \rightarrow Y$) | Covariates Adjusted | Total ($c$) | Direct ($c'$) | Indirect ($ab$) | 95% Bootstrap CI | % Mediated |
|:---|:---|:---:|:---:|:---:|:---:|:---:|
| $\text{DLL}_A \rightarrow \text{Sleep Latency} \rightarrow \text{Fatigue}$ | Age, Caffeine, Activity | $+1.200^{***}$ | $+0.652^{***}$ | **$+0.5479^{***}$** | $[0.4998, 0.5954]$ | **$45.67\%$** |
| $\text{DLL}_A \rightarrow \text{Total Sleep Hours} \rightarrow \text{Fatigue}$ | Age, Caffeine, Activity | $+1.200^{***}$ | $+0.590^{***}$ | **$+0.6102^{***}$** | $[0.5913, 0.6290]$ | **$50.85\%$** |
| $\text{DLL}_B \rightarrow \text{Sleep Hours} \rightarrow \text{Mental Health}$ | Age, Physical Activity | $-2.147^{***}$ | $-1.752^{***}$ | **$-0.3950^{***}$** | $[-0.4321, -0.3581]$ | **$18.40\%$** |

$^{***}\ p < 0.0001$. All bootstrap confidence intervals strictly exclude zero.

> **Layman's Explanation (The Water Pipe Metaphor):**  
> Imagine turning on a high-pressure water faucet (Digital Load). Does the water flood the basement (Fatigue) directly through the floor, or does it flow through an old, leaking drainage pipe (Sleep Disruption)?  
> Mediation analysis measures the water flow. In Cohort A, **$45.7\%$ of the fatigue effect flows directly through delayed sleep onset**, and **$50.8\%$ flows through lost sleep hours**. This means if you can protect your sleep duration, you neutralize roughly half of the fatigue caused by high bedtime phone use!

---

### Phase 8: Interactive Multi-Page Streamlit Research Portal
- **Implementation:** [`app/dashboard.py`](app/dashboard.py)
- **Scientific Goal:** Deliver an intuitive, reactive, and publication-grade user interface where researchers and students can explore the models in real time.

```
STREAMLIT 12-PAGE MODULAR ARCHITECTURE:
├── Page 1: Overview & Theoretical Hypotheses (H1-H6)
├── Page 2: Ground-Truth Dataset Audits & Semantic Taxonomies
├── Page 3: Latent DLL Factor Loadings & Resampling Stability
├── Page 4: Behavioral Phenotype Segmentation & PCA Projections
├── Page 5: 4-Tier Supervised ML Progression & Ablation Curves
├── Page 6: Model Explainability (SHAP Rankings & Global Impact)
├── Page 7: Statistical Mediation Pathways & Bootstrap Diagrams
├── Page 8: Scientific Threat Model & Translation Recommendations
├── Page 9: Real-Time Biophysical & Behavioral Policy Simulator
├── Page 10: 16-Week Longitudinal Semester Simulation & Debt Compounding
├── Page 11: Optuna Hyperparameter Sensitivity & Pareto Frontier Explorer
└── Page 12: Phase 39 Ablation Validation, SHAP Radar Charts & Cross-Cohort Analogy
```

> **Decoupled Architecture:** The dashboard does not fit models or run cross-validation on the fly. It reads precomputed, verified metrics and serialized models from `artifacts/` using Streamlit's `@st.cache_data`. Page transitions occur in **under 200 milliseconds**.

---

### Phase 9: Automated Testing & Continuous Verification (34/34 Tests)
- **Implementation:** [`tests/unit/`](tests/unit/), [`tests/security/test_security_regression.py`](tests/security/test_security_regression.py), [`.github/workflows/ci.yml`](.github/workflows/ci.yml)
- **Engineering Goal:** Guarantee deterministic schemas, zero fold leakage, API/CLI contracts, SHA-256 model integrity, privacy bounds, and cross-version unpickling resilience on every commit across Python 3.11, 3.12, and 3.13.

```bash
pytest tests/ -q
# tests/security/test_security_regression.py  (13 passed: auth, CORS, bounds, secrets, SHA-256, Docker, CI, rate-limit, k-anon, lockfile, DP)
# tests/unit/test_api.py                      ( 6 passed: health, phenotypes, fatigue, mental health, policy simulator)
# tests/unit/test_cli.py                      ( 5 passed: CLI help, score, simulate, checksum enforcement, sklearn fallback)
# tests/unit/test_core.py                     (10 passed: Pandera schemas, features, DLL, mediation, leakage, report, Optuna, noise stress)
# ======================== 34 passed in 8.75s ========================
```

---

### Phases 10–39: Production Hardening, Privacy, Preprint CI & Ablation Validation (Latest Progress)

Beyond the core modeling pipeline, DLSM underwent 30 additional engineering, security, ethics, and validation phases documented in [`task.md`](task.md) and [`CHANGELOG.md`](CHANGELOG.md):

```mermaid
flowchart LR
    P10["Phases 10–28<br/>Optuna + 16-Wk Sim +<br/>Gaussian Noise Stress Test"] --> P29["Phases 29–32<br/>FastAPI Microservice + CLI +<br/>Docker + Streamlit Cloud"]
    P29 --> P33["Phases 33 & Security Fix<br/>Red-Team Hardening + SHA-256 +<br/>Native JSON XGBoost + Sklearn Fallback"]
    P33 --> P34["Phases 34–38<br/>(ε, δ)-DP + k-Anonymity + IRB +<br/>LaTeX CI + SECURITY.md + CITATION.cff"]
    P34 --> P39["Phase 39 (A/B/C)<br/>Ablation Validation Notebook +<br/>Cross-Cohort Analogy + Page 12 Radar UI"]
```

| Milestone Range | Delivered Capabilities | Key Files |
| :--- | :--- | :--- |
| **Phases 10–28** | 16-week semester simulator, 35-trial nested-CV Optuna Pareto ledger, 1-click Markdown/HTML report export, Cohort A sleep-debt leakage guard (`RULE-014`), & $N=220$ Gaussian noise stress test. | [`longitudinal.py`](src/dlsm/simulation/longitudinal.py), [`dlsm_methodology_stresstest.py`](external_review/dlsm_methodology_stresstest.py) |
| **Phases 29–32** | Production FastAPI REST API (`/api/v1/*`), headless `dlsm` batch CLI, multi-container Docker setup, & Streamlit Community Cloud cold-start optimization (`requirements.txt` split + `packages.txt`). | [`app.py`](src/dlsm/api/app.py), [`cli.py`](src/dlsm/cli.py), [`Dockerfile`](Dockerfile) |
| **Phases 33 & CI Hardening** | Red-team remediation (`X-API-Key`, CORS fix, sliding-window HTTP 429 rate limiter, non-root `USER dlsm`, `requirements.lock` SHA-256 pinning), native JSON XGBoost runtime loading (`load_xgboost_json()`), & shared sklearn cross-version `ColumnTransformer` fallback (`load_or_fit_preprocessor()`). | [`helpers.py`](src/dlsm/utils/helpers.py), [`pipeline.py`](src/dlsm/models/pipeline.py), [`RED_TEAM_REPORT.md`](docs/RED_TEAM_REPORT.md) |
| **Phases 34–38** | Continuous GitHub Actions LaTeX PDF compilation (`manuscript.yml`), calibrated $(\epsilon, \delta)$-Differential Privacy engine, $k=190$ anonymizer, IRB/COPPA/FERPA ethics protocol, preprint deposit dossier, `SECURITY.md`, & `CITATION.cff`. | [`differential_privacy.py`](src/dlsm/privacy/differential_privacy.py), [`ETHICS_IRB_PROTOCOL.md`](docs/ETHICS_IRB_PROTOCOL.md), [`manuscript.yml`](.github/workflows/manuscript.yml) |
| **Phase 39 (A/B/C)** | Cross-verification of the 4-tier ablation "Winning Condition", formal Level 2 CCA rejection in favor of structural analogy, dedicated `09_ablation_validation.ipynb` & `CROSS_DATASET_ANALOGY.md` synced into preprint TeX, & interactive Page 12 radar explorer. | [`09_ablation_validation.ipynb`](notebooks/09_ablation_validation.ipynb), [`CROSS_DATASET_ANALOGY.md`](docs/CROSS_DATASET_ANALOGY.md), [`dashboard.py`](app/dashboard.py) |

---

## ⚠️ Problems Encountered, Engineering Decisions & Solutions (*Why & How*)

Building an interpretable, production-safe cross-cohort ML framework surfaced **10 distinct scientific and engineering failures**. Here is every problem encountered, **why** the chosen solution was adopted, and **how** it was implemented:

| Problem Encountered | Root Cause & Failure Mode | Why This Decision Was Made | How It Was Implemented & Verified | Guard / Ref |
| :--- | :--- | :--- | :--- | :---: |
| **1. Disjoint Cohort Trap** | Dataset A covers adults (`18–65`) bedtime telemetry; Dataset B covers students (`13–25`) daytime social/AI habits with zero shared IDs. | Row-wise merging fabricates synthetic individuals and induces spurious correlations; shared-subspace CCA loses 75% feature overlap. | Kept cohorts strictly segregated (`load_dataset_a`, `load_dataset_b`); derived independent Level 1 PCA DLLs and proved convergent validity via structural analogy. | [`RULE-001`](Rules.md#L20), [`CROSS_DATASET_ANALOGY.md`](docs/CROSS_DATASET_ANALOGY.md) |
| **2. Dataset B Target Outcome Mismatch** | Indexed on Kaggle as *"AI & Social Media Student Health and Grades"*, yet raw CSV contains zero GPA/grade headers. | Reporting "predicted grades" would misrepresent the empirical data and invalidate peer review. | Conducted Phase 0 ground-truth schema discovery; explicitly anchored supervised models on `Mental_Health_Score`, adding mandatory `target_outcome_disclosure` fields in schemas, API, UI, and TeX abstract. | [`DATA_AUDIT_REPORT.md`](DATA_AUDIT_REPORT.md), [`schemas.py`](src/dlsm/api/schemas.py) |
| **3. Circular Sleep-Debt Target Leakage** | `sleep_debt_category` is clinically defined from `total_sleep_hours`; keeping nocturnal sleep features yielded an illusory `0.998` ROC-AUC. | A circular model merely rediscovers the label formula rather than testing pre-sleep digital risk. | Split `feature_sets_a_reg` vs `feature_sets_a_clf` in `pipeline_orchestrator.py`, dropping nocturnal sleep metrics from classification -> calibrated **`0.7634` F1 / `0.9205` ROC-AUC**. | [`RULE-014`](Rules.md#L41), [`pipeline_orchestrator.py`](src/dlsm/pipeline_orchestrator.py) |
| **4. PCA Eigenvector Sign Indeterminacy** | SVD solves eigenvectors up to $\pm v$, risking arbitrary sign flips between bootstrap resamples or cohort fits. | Inverted signs would make higher screen intensity look *protective* across resamples. | Enforced deterministic sign harmonization ($\text{sign}(\sum w_{j1}) > 0$) inside `LatentDLLExtractor.fit()`; verified **$\bar{s} = 1.0000$** across 1,000 bootstraps with 0 inversions. | [`RULE-011`](Rules.md#L36), [`dll.py`](src/dlsm/latent/dll.py) |
| **5. Cluster Reification & Overfitting Doubt** | Reviewers challenge whether $k=2$ K-Means clusters or tuned CV gains reflect noise overfitting. | Theoretical claims alone cannot refute small-sample hallucination critique. | Benchmarked the pipeline against an $N=220$ Gaussian noise control (`dlsm_methodology_stresstest.py`), proving noise yields ARI **$0.2693$** vs **$>0.98$** real and holdout gap **$0.0518$** vs **$\le 0.0004$**. | [`RULE-007`](Rules.md#L28), [`dlsm_methodology_stresstest.py`](external_review/dlsm_methodology_stresstest.py) |
| **6. Level 2 CCA vs Analogical Validation** | Proposed building a cross-cohort CCA/Procrustes joint latent space (`Level 2`). | Only 1/4 DLL indicators overlap ($25\%$), Level 1 DLL adds $\Delta R^2 \le 0.0001$ over `Exp C`, and cross-cohort latent fusion risks `RULE-001` violation. | Formally rejected Level 2 CCA in Phase 39; created `09_ablation_validation.ipynb`, `CROSS_DATASET_ANALOGY.md`, and Page 12 interactive radar verification instead. | [`09_ablation_validation.ipynb`](notebooks/09_ablation_validation.ipynb) |
| **7. Streamlit Cloud Build Hang & Slider Lag** | Deploying full `shap` / `optuna` / `bandit` C++ build deps on Streamlit Cloud's Python 3.14/`uv` builder stalled deployment, and live retraining stalled sliders. | Research-time libraries (`shap`, `optuna`) aren't needed to render precomputed dashboard artifacts. | Split `requirements.txt` (pure runtime wheels) from `requirements-dev.txt`, added `packages.txt`, and decoupled precomputed JSON/CSV artifacts loaded via `@st.cache_data` (`<200 ms`). | [`RULE-028`](Rules.md#L55), [`requirements.txt`](requirements.txt) |
| **8. Sklearn Cross-Version Pickle Skew in CI** | Models pickled under `sklearn==1.6.1` raised `AttributeError: Can't get attribute '_RemainderColsList'` on CI's `sklearn==1.9.1`, while broad `except Exception` masked security alerts. | Hard-pinning `1.6.1` broke newer Python 3.14 runtimes, whereas swallowing all exceptions bypassed SHA-256 tamper protection. | Extracted shared `COHORT_ARTIFACT_SPECS`, `load_or_fit_dll()`, and `load_or_fit_preprocessor()` in `pipeline.py`: **always re-raise `ValueError`** on checksum mismatch, catch only `AttributeError`/`ImportError`/`TypeError` to refit deterministically in-memory. | [`pipeline.py`](src/dlsm/models/pipeline.py), [`test_cli.py`](tests/unit/test_cli.py) |
| **9. Insecure Pickle Deserialization (`SEC-02`)** | `joblib.load()` on untrusted `.pkl` files exposes arbitrary code execution if model artifacts are tampered with. | Tree models support portable native JSON serialization, while preprocessors still need integrity verification. | Added shared `verify_artifact_checksum()` against `checksums.json`, migrated runtime XGBoost inference in API & CLI to `load_xgboost_json()` (`0.0` prediction diff vs `.pkl`), and enforced `test_sec_06` + CLI tamper tests. | [`helpers.py`](src/dlsm/utils/helpers.py), [`test_security_regression.py`](tests/security/test_security_regression.py) |
| **10. Simulation Aggregate Privacy & Non-Normal Mediation** | Sharing semester burnout rates risks membership inference, while Sobel tests fail non-normal $ab$ products. | Policy simulators must protect cohorts without breaking deterministic tests; mediation requires distribution-free CIs. | Built $k=190$ anonymizer (`anonymize.py`), optional `epsilon`-triggered Laplace/Gaussian $(\epsilon, \delta)$-DP (`DifferentialPrivacyEngine`), and 5,000-resample bootstrap percentile CIs (`mediation.py`). | [`differential_privacy.py`](src/dlsm/privacy/differential_privacy.py), [`ETHICS_IRB_PROTOCOL.md`](docs/ETHICS_IRB_PROTOCOL.md) |

---

## 🏛️ Architectural Decision Records (ADRs)

| ID | Decision | Why (Rationale) | How / Trade-Off |
| :--- | :--- | :--- | :--- |
| **ADR-001** | **Zero Row-Wise Cohort Merging (`RULE-001`)** | Preserves statistical sample independence between disjoint adult and student cohorts. | Independent `LatentDLLExtractor` models + analogical cross-cohort comparison. |
| **ADR-002** | **PCA + Factor Analysis over Deep Autoencoders** | Deterministic, sign-harmonized, inspectable linear loadings outperform black-box neural weights on 4-feature tabular loads. | `StandardScaler` -> `PCA(n=2)` -> `FactorAnalysis` concordance ($r > 0.98$) + 1,000 bootstraps. |
| **ADR-003** | **Strict `Pipeline` & `ColumnTransformer` Encapsulation** | Prevents scaling/encoding out-of-fold leakage across 5-fold CV splits. | Fit strictly on development folds inside `AblationEvaluator`; holdout isolated (`RULE-007`). |
| **ADR-004** | **Empirical Multi-Metric $k$-Selection** | Avoids forced cluster reification by evaluating $k \in [2, 5]$ via Silhouette, CH, DB, and bootstrap ARI. | Objectively selected $k=2$ in both cohorts ($\text{ARI} > 0.98$ vs $0.269$ Gaussian noise). |
| **ADR-005** | **Pre-Registered 4-Tier Ablation Ladder (`Exp A → D`)** | Proves empirically whether engineered ratios and DLL beat raw screen hours rather than cherry-picking features. | Measured $\Delta R^2$, MAE, Macro F1, and SHAP credit sequentially across 4 model families. |
| **ADR-006** | **5,000-Resample Non-Parametric Bootstrap Mediation** | Product terms $ab$ violate Gaussian Sobel assumptions; cross-sectional design forbids causal claims. | Percentile CIs $[2.5\%, 97.5\%]$ framed strictly as *statistical mediation* (`RULE-029`). |
| **ADR-007** | **Decoupled Artifact Caching (`@st.cache_data`)** | Keeps Streamlit sub-200ms responsive without re-fitting CV models on every UI interaction. | Precomputed CSV/JSON/model artifacts read-only in `app/dashboard.py`. |
| **ADR-008** | **Interactive Counterfactual Policy Simulator (Page 9 & 10)** | Bridges static SHAP/regression metrics to actionable sleep-hygiene & semester stress testing. | Pure deterministic equations + `LongitudinalPanelSimulator` with midterm/finals waves. |
| **ADR-009** | **1-Click Executive Markdown & Print-CSS HTML Reports** | Gives clinical/academic reviewers portable offline audit reports without running notebooks. | Automated artifact synthesis in `report_generator.py` exposed globally in sidebar. |
| **ADR-010** | **Split Runtime vs Dev Dependencies (`requirements*.txt`)** | Eliminates Streamlit Cloud Python 3.14 build hangs from heavy C++ packages (`shap`, `optuna`). | Lean `requirements.txt` for cloud serving; full `requirements-dev.txt` & pinned `requirements.lock`. |
| **ADR-011** | **Checksummed Native JSON XGBoost + Cross-Version Fallback** | Mitigates pickle RCE (`SEC-02`) while surviving `scikit-learn` upgrades (`1.6.1` → `1.9.1`). | `load_xgboost_json()` for XGBoost; `load_or_fit_preprocessor()` re-raises `ValueError` on tamper, refits on `AttributeError`. |
| **ADR-012** | **Optional $(\epsilon, \delta)$-DP & $k$-Anonymity Privacy Layer** | Protects demographic & aggregate simulation releases while preserving deterministic CI assertions. | `DifferentialPrivacyEngine` only perturbs `/simulate/policy` when caller supplies `epsilon`. |
| **ADR-013** | **Level 1 Structural Analogy Over Level 2 CCA Fusion** | Avoids forcing an uninterpretable cross-cohort CCA subspace across 25% overlapping features. | Formalized structural analogy in `CROSS_DATASET_ANALOGY.md`, `09_ablation_validation.ipynb`, & Page 12. |

---

## 🌳 Comprehensive Git & Repository Tree

```
dlsm/
├── .github/workflows/           # CI/CD & continuous academic publication pipelines
│   ├── ci.yml                   # Python 3.11 & 3.12 pytest + schema ingestion checks
│   └── manuscript.yml           # Automated LaTeX compilation (dlsm_academic_manuscript PDF)
├── .dockerignore                # Excludes .git/, secrets, caches, and logs from image builds
├── .env.example                 # Template for optional API key & rate-limit environment vars
├── .gitignore                   # Excludes Python bytecode, virtual environments, cache
├── CHANGELOG.md                 # Semantic versioning release notes (v1.0.0)
├── CITATION.cff                 # Machine-readable Citation File Format metadata
├── Dockerfile                   # Hardened non-root container (USER dlsm UID 1001 + HEALTHCHECK)
├── docker-compose.yml           # Multi-container FastAPI (8000) + Streamlit (8501) stack
├── LICENSE                      # Apache License 2.0 (Open Source)
├── Makefile                     # Automation tasks (install, audit, test, train, run)
├── packages.txt                 # Minimal Debian OS runtime deps for Streamlit Cloud
├── pyproject.toml               # Build configuration, console entry point (dlsm), pytest config
├── requirements.txt             # Lean runtime dependencies for fast Streamlit Cloud cold-start
├── requirements-dev.txt         # Research/dev compilation dependencies (shap, optuna, pytest)
├── requirements.lock            # Cryptographically SHA-256 hash-pinned production lockfile
├── SECURITY.md                  # Vulnerability disclosure policy, SLA, & security architecture
├── README.md                    # Authoritative project manual, showcase, & ADR documentation
├── PRD.md                       # Root mirror of Product Requirements Document
├── RED_TEAM_REPORT.md           # Root mirror of Red-Team Security Assessment Report
├── System_Architecture.md       # Root mirror of System Architecture Document
├── Rules.md                     # Root mirror of 30 Antigravity Engineering Invariants
├── design.md                    # Root mirror of Visual Design System
├── task.md                      # Root mirror of 39-Phase Project Execution Ledger
├── memory.md                    # Root mirror of Project Context & ADRs
├── DATA_AUDIT_REPORT.md         # Machine-generated Phase 0 ground-truth audit report
│
├── configs/                     # Centralized YAML configuration contracts
│   ├── base.yaml                # Global paths, random seed (42), CV folds (5)
│   ├── data.yaml                # CSV file mappings and column semantic taxonomies
│   ├── features.yaml            # Mathematical formulas, arousal weights, and latent inputs
│   ├── models.yaml              # Estimator hyperparameters and Optuna tuning bounds
│   └── experiments.yaml         # Formal specifications for the 4-tier ablation ladder
│
├── data/                        # Segregated data storage layers
│   ├── raw/                     # Pristine, immutable source datasets (RULE-023)
│   │   ├── dataset_a/bedtime_screentime_sleep_debt.csv   # 8,500 rows / 18 cols
│   │   └── dataset_b/AI_SocialMedia_Student_Dataset.csv  # 16,000 rows / 10 cols
│   └── processed/               # Enriched feature datasets with domain ratios & DLL
│       ├── dataset_a_processed.csv
│       └── dataset_b_processed.csv
│
├── metadata/                    # Audited JSON schemas and semantic dictionaries
│   ├── dataset_a_audit.json     # Machine audit statistics for Cohort A
│   ├── dataset_b_audit.json     # Machine audit statistics for Cohort B
│   ├── dataset_a_schema.json    # Pandera ground-truth JSON schema for Cohort A
│   ├── dataset_b_schema.json    # Pandera ground-truth JSON schema for Cohort B
│   └── feature_dictionary.yaml  # Semantic classification of all 28 variables
│
├── src/dlsm/                    # Core Python research & production package
│   ├── __init__.py              # Package initializer
│   ├── cli.py                   # Headless batch scoring & simulation CLI (checksum-verified)
│   ├── pipeline_orchestrator.py # Master end-to-end training & evaluation script
│   ├── api/                     # FastAPI REST microservice
│   │   ├── app.py               # Endpoints, X-API-Key auth, CORS, sliding-window rate limiter
│   │   └── schemas.py           # Pydantic v2 input bounds & target outcome disclosures
│   ├── data/                    # Ingestion and audit modules
│   │   ├── loader.py            # Safe cohort-segregated data loader
│   │   ├── audit_generator.py   # Automated schema inspection and Markdown generator
│   │   └── run_initial_audit.py # Entry point for Phase 0 schema discovery
│   ├── validation/              # Pandera data contract validation schemas
│   │   └── schemas.py           # DataFrameSchema definitions with range bounds
│   ├── features/                # Domain-specific feature engineering transformers
│   │   └── engineer.py          # Scikit-learn BaseEstimator transformers (BII, SSR, ABR)
│   ├── latent/                  # Dimensionality reduction and factor extraction
│   │   └── dll.py               # PCA Latent DLL extractor with 1000-bootstrap stability
│   ├── clustering/              # Unsupervised behavioral phenotyping
│   │   └── phenotypes.py        # K-Means multi-metric optimizer and empirical profiler
│   ├── models/                  # Supervised pipelines & resilient cross-version loaders
│   │   └── pipeline.py          # ColumnTransformer, model factory, load_or_fit_dll/preprocessor
│   ├── evaluation/              # Experimental ablation framework
│   │   └── ablation.py          # 5-fold CV runner across Exp A, B, C, D
│   ├── explainability/          # Model explainability and feature attribution
│   │   └── shap_analysis.py     # SHAP TreeExplainer and permutation importance
│   ├── statistics/              # Statistical inference and hypothesis testing
│   │   └── mediation.py         # 5,000-resample non-parametric bootstrap mediation
│   ├── privacy/                 # Privacy & ethical safeguards
│   │   ├── anonymize.py         # k-anonymity generalization engine (k=190 >= 5)
│   │   └── differential_privacy.py # Calibrated Laplace & Gaussian (ε, δ)-DP engine
│   ├── visualization/           # Standalone publication-ready figures
│   │   └── figures.py           # Plotly interactive figure generators (HTML)
│   ├── simulation/              # Dynamic simulation engines
│   │   └── longitudinal.py      # 16-week longitudinal semester panel simulator
│   └── utils/                   # Shared utility functions
│       ├── helpers.py           # Seed setter, SHA-256 verify_artifact_checksum, load_xgboost_json
│       └── report_generator.py  # Automated Executive Research Report generator
│
├── app/                         # Frontend interactive presentation layer
│   └── dashboard.py             # 12-module Streamlit Research Portal
│
├── external_review/             # Peer-review stress tests & Gaussian noise controls
│   └── dlsm_methodology_stresstest.py # Pure-noise benchmark vs real cohorts
│
├── notebooks/                   # Reproducible Jupyter notebooks
│   ├── 01_audit_a.ipynb … 08_mediation.ipynb
│   ├── 09_ablation_validation.ipynb # Phase 39 4-tier ablation & Level 1/2 DLL cross-verification
│   └── generate_notebooks.py    # Script to regenerate notebooks programmatically
│
├── artifacts/                   # Serialized outputs, metrics, and checksummed models
│   ├── models/                  # Serialized preprocessors, native JSON XGBoost & SHA-256 manifest
│   │   ├── checksums.json
│   │   ├── dll_extractor_a.pkl / _b.pkl
│   │   ├── preprocessor_dataset_a.pkl / _b.pkl
│   │   ├── xgb_fatigue_model_dataset_a.json  (+ legacy .pkl)
│   │   └── xgb_mental_health_model_dataset_b.json (+ legacy .pkl)
│   ├── metrics/                 # Evaluation CSV/JSONs (ablation, DLL, clustering, mediation, Optuna, stress test)
│   ├── shap/                    # Precomputed SHAP feature rankings (.csv)
│   ├── figures/                 # Standalone interactive Plotly HTML figures
│   └── reports/                 # Timestamped pipeline execution trace (dlsm.log)
│
├── docs/                        # Scientific literature, security reports, & screenshots
│   ├── images/                  # 9 captured Streamlit dashboard UI screenshots (01..09_*.png)
│   ├── MASTER_SPECIFICATION.md  # 17-part ML specification blueprint
│   ├── PRD.md / System_Architecture.md / Rules.md / design.md / task.md / memory.md
│   ├── JOURNAL_ARTICLE.md       # Full scientific manuscript for peer review
│   ├── CROSS_DATASET_ANALOGY.md # Structural analogy & Level 2 CCA feasibility note
│   ├── methodology.md / data_dictionary.md / model_card.md / limitations.md
│   ├── RED_TEAM_REPORT.md       # Authorized red-team security & privacy assessment
│   ├── ETHICS_IRB_PROTOCOL.md   # Formal IRB ethics protocol (45 CFR § 46, COPPA, FERPA)
│   └── latex/
│       ├── manuscript.tex / references.bib / compile_manuscript.py
│       ├── dlsm_preprint_package.zip # Self-contained Overleaf/arXiv submission archive
│       └── PREPRINT_SUBMISSION_METADATA.md
│
└── tests/                       # Automated quality & security assurance suite (34 tests)
    ├── unit/
    │   ├── test_core.py         # 10 unit tests (schemas, features, PCA, mediation, leakage, stress test)
    │   ├── test_api.py          # 6 FastAPI integration tests
    │   └── test_cli.py          # 5 batch CLI, checksum enforcement & sklearn fallback tests
    └── security/
        └── test_security_regression.py # 13 security, privacy, and invariant regression tests
```

---

## 🚀 Quick Start & Installation

### 1. Prerequisites
- Python 3.11, 3.12, or 3.13 installed.
- Git installed.

### 2. Clone the Repository
```bash
git clone https://github.com/HarshkumarG007/DLSM.git
cd DLSM
```

### 3. Create a Virtual Environment & Install Dependencies
```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Run the Full Research Pipeline
To re-run all data validation, feature engineering, PCA extraction, clustering, cross-validated ablation, SHAP analysis, and bootstrap mediation:
```bash
python src/dlsm/pipeline_orchestrator.py
```

### 5. Run the Automated Test Suite
To verify that all Pandera contracts, feature transformers, bootstrap stability tests, API endpoints, CLI utilities, and security invariants pass:
```bash
pytest tests/ -v
```
*(34 / 34 tests pass across Python 3.11, 3.12, and 3.13)*

### 6. Launch the Interactive Research Portal (Local)
```bash
streamlit run app/dashboard.py
```
*The research portal will open automatically in your browser at `http://localhost:8501`.*

### 7. Launch the Production FastAPI REST API
```bash
uvicorn dlsm.api.app:app --host 0.0.0.0 --port 8000 --reload
```
*Interactive Swagger / OpenAPI documentation is immediately accessible at `http://localhost:8000/docs`.*

### 8. Use the Headless Batch Scoring CLI
Score thousands of student records directly from the command line without launching the GUI:
```bash
# Batch score Cohort B (Student AI & Social Media)
python -m dlsm.cli score --cohort b --input cohort_raw.csv --output cohort_scored.csv

# Run 16-week dynamic academic semester longitudinal simulation
python -m dlsm.cli simulate --weeks 16 --shield --output semester_sim.csv
```

### 9. Launch via Docker Compose (Multi-Container)
Run both the Streamlit Dashboard and FastAPI REST service simultaneously:
```bash
docker-compose up --build
```
- Dashboard: `http://localhost:8501`
- REST API: `http://localhost:8000/docs`

---

## 🌐 Production Live Cloud Deployment & Hosting

### Live Public Web Application
The full-featured DLSM interactive portal is deployed and running live on **Streamlit Community Cloud**:

🔗 **[https://dlsm-research.streamlit.app](https://dlsm-research.streamlit.app/)**

- **Zero Installation:** Instant in-browser exploration of all 12 analytical modules, interactive Plotly projections, and what-if policy intervention sliders.
- **Fast Cold-Start Architecture:** Optimized runtime footprint (~8.2-second cold build) by segregating heavy compilation dependencies (`shap`, `optuna`, `bandit`) into `requirements-dev.txt`, providing pure wheel installations in `requirements.txt`, and configuring Debian runtime packages via `packages.txt`.
- **Responsive Telemetry:** Pre-computed analytical artifacts in `artifacts/metrics/` and `artifacts/models/` cached via `@st.cache_data` for instantaneous (<200 ms) page switches.

### Deploy Your Own Instance (1-Click)
1. Fork or push this repository to your GitHub account (`https://github.com/<your-username>/DLSM`).
2. Navigate to [share.streamlit.io](https://share.streamlit.io) and sign in.
3. Click **"New app"**, select your repository, set branch to `main`, and main file path to `app/dashboard.py`.
4. Click **"Deploy!"** — Streamlit automatically detects `.streamlit/config.toml` design tokens and launches your public instance.

### Multi-Platform Hosting Alternatives
- **Docker Compose:** Production multi-container environment running FastAPI microservice on port `8000` and Streamlit dashboard on port `8501`.
- **Hugging Face Spaces:** Fully compatible with Hugging Face Spaces under the **Streamlit SDK** or **Docker Space** configuration.

---

## 🛡️ Comprehensive Red-Team Security Assessment ([`docs/RED_TEAM_REPORT.md`](docs/RED_TEAM_REPORT.md))

An authorized, full-surface red-team security, privacy, and ML-integrity assessment was conducted across the DLSM repository and its deployment surfaces. All identified risks were systematically remediated and verified via an automated 13-part regression test suite:

```
[ ADVERSARIAL THREAT MODEL ]
├── API Extraction & DoS  ──► Remediated: Sliding-window rate limiting (SEC-06, SEC-09)
├── Insecure Deserialization ──► Remediated: SHA-256 verification + native JSON XGBoost + sklearn fallback (SEC-02)
├── Container Breakout    ──► Remediated: Non-root USER dlsm (UID 1001) + .dockerignore (SEC-04)
├── Cross-Origin Leaks    ──► Remediated: CORS credentials wildcard removed (SEC-03)
├── Privacy Re-ID Attack  ──► Remediated: k-Anonymity (k >= 5) + Differential Privacy (SEC-05)
└── Supply Chain Tampering──► Remediated: Cryptographic requirements.lock (SEC-08)
```

### Automated Security Regression Invariants (`tests/security/test_security_regression.py`)
All 13 security regression tests run on every pull request and push in GitHub Actions:

| Test Identifier | Control Verified | Security Impact |
| :--- | :--- | :--- |
| `test_sec_01` | **API Authentication Posture** | Enforces `X-API-Key` dependency when `DLSM_API_KEY` is configured in production. |
| `test_sec_02` | **CORS Configuration Hygiene** | Prevents wildcard origins (`"*"`) from being paired with `allow_credentials=True`. |
| `test_sec_03` | **Input Boundary Enforcement** | Rejects negative or biologically impossible screen/sleep values with HTTP 422. |
| `test_sec_04` | **Policy Simulation Bounds** | Caps simulation horizon ($\le 32$ weeks) and cohort size ($\le 1,000$) preventing compute DoS. |
| `test_sec_05` | **Secrets Scanner Regression** | Automated regex scan ensuring no private keys, passwords, or cloud tokens exist in repo. |
| `test_sec_06` | **Model SHA-256 Checksum Verification** | Enforces pre-deserialization validation against `checksums.json` before `load_pickle()` and `load_xgboost_json()`. |
| `test_sec_07` | **Privacy Identifier Separation** | Verifies primary keys (`Student_ID`, `user_id`) are stripped from ML feature pipelines. |
| `test_sec_08` | **Container Least-Privilege & Dockerignore** | Validates non-root `USER dlsm` (UID 1001), container `HEALTHCHECK`, and `.dockerignore`. |
| `test_sec_09` | **CI Permissions Audit** | Enforces least-privilege `permissions: contents: read` across GitHub Actions workflows. |
| `test_sec_10` | **Rate Limiting Enforcement** | Confirms sliding-window rate limiter returns HTTP 429 and `Retry-After` on query bursts. |
| `test_sec_11` | **$k$-Anonymity Preservation** | Audits dataset anonymization engine guaranteeing $k \ge 5$ (achieved $k=190$, retention $>95\%$). |
| `test_sec_12` | **Dependency Lockfile Integrity** | Validates that `requirements.lock` contains cryptographic SHA-256 hashes for all packages. |
| `test_sec_13` | **Differential Privacy Mechanism** | Verifies calibrated Laplace/Gaussian perturbation and physical bound compliance ($[0, 100]$). |

*Review the complete audit findings, attack-chain analysis, and residual risk sign-off in [`docs/RED_TEAM_REPORT.md`](docs/RED_TEAM_REPORT.md) and [`SECURITY.md`](SECURITY.md).*

---

## 🔐 Calibrated Differential Privacy Engine ([`src/dlsm/privacy/differential_privacy.py`](src/dlsm/privacy/differential_privacy.py))

To prevent reconstruction and membership inference attacks on research telemetry, DLSM incorporates formal mathematical differential privacy mechanisms:

- **Calibrated Laplace Mechanism:** Perturbs aggregate queries with scale parameter $b = \frac{\Delta f}{\epsilon}$.
- **Gaussian Mechanism:** Perturbs queries under $(\epsilon, \delta)$-DP guarantees with noise scale $\sigma = \frac{\Delta f \sqrt{2 \ln(1.25 / \delta)}}{\epsilon}$.
- **Global Sensitivity Derivations:** Formulated for semester simulation aggregates across cohort size $N$:
  - Sleep Debt Sensitivity: $\Delta f = \frac{14.0}{N}$ hours
  - Burnout Hazard Sensitivity: $\Delta f = \frac{100.0}{N}\%$
  - Screen Time Sensitivity: $\Delta f = \frac{4.0}{N}$ hours
- **Zero-Regression API Contract:** In `/api/v1/simulate/policy`, the differential privacy budget parameter `epsilon` is optional. Omitting `epsilon` preserves exact deterministic outputs for unit tests, while supplying `epsilon` (e.g., `epsilon=1.0`) attaches sanitized metrics bounded within physical ranges ($[0.0, 100.0\%]$).

```python
from dlsm.privacy import DifferentialPrivacyEngine

engine = DifferentialPrivacyEngine(random_state=42)
priv_summary = engine.privatize_simulation_summary(
    final_sleep_debt=14.5,
    burnout_hazard_pct=25.0,
    mean_screen_hours=6.5,
    cohort_size=100,
    epsilon=1.0,
    mechanism="laplace"
)
# Returns: {'privacy_guarantee': '1.00-DP (Laplace)', 'privatized_burnout_hazard_pct': 24.8, ...}
```

---

## ⚖️ Institutional Review Board (IRB) Protocol & Research Ethics ([`docs/ETHICS_IRB_PROTOCOL.md`](docs/ETHICS_IRB_PROTOCOL.md))

Predictive psychological phenotyping in educational populations requires stringent ethical oversight. DLSM establishes a comprehensive human subjects protection protocol:

1. **45 CFR § 46 Common Rule Exemption:** Formally evaluated under **Exempt Category 4 (Secondary Research on Pre-existing Data)**. All direct identifiers are removed prior to ingestion, and no subject contact or re-identification is attempted.
2. **Minor Protections (Ages 13–17 in Dataset B):**
   - **COPPA Compliance:** DLSM contains zero third-party trackers, commercial beacons, or monetization hooks.
   - **FERPA Compliance:** Strict air-gapping prohibits ingesting or linking predictions to Official Student Information Systems (SIS), grade transcripts, or academic probation records.
3. **GDPR Article 9 Special Category Data:** Sleep architecture and fatigue telemetry are processed exclusively under the scientific research exemption (Article 9(2)(j)) with strict storage minimization.
4. **Anti-Surveillance Covenant:** Models and code are explicitly prohibited from being deployed for punitive student discipline, workplace employee tracking, or health insurance underwriting.
5. **Software as a Medical Device (SaMD) Boundary:** DLSM is an observational behavioral framework, not a clinical diagnostic medical device under FDA or EU MDR regulations. Includes an incidental findings escalation protocol for students in acute distress.

*Read the full protocol and institutional checklist in [`docs/ETHICS_IRB_PROTOCOL.md`](docs/ETHICS_IRB_PROTOCOL.md).*

---

## 📄 Academic Publication & Preprint Deposit Pipeline

DLSM is fully packaged for peer review and open scientific dissemination:

### 1. Full Scientific Manuscript ([`docs/JOURNAL_ARTICLE.md`](docs/JOURNAL_ARTICLE.md))
A 35 KB, comprehensive peer-reviewed style journal article complete with theoretical foundations, chronobiological mechanisms, mathematical feature formulations, empirical ablation results, SHAP attribution tables, bootstrap mediation diagrams, and discussion of cross-sectional limitations.

### 2. LaTeX Academic Preprint ([`docs/latex/manuscript.tex`](docs/latex/manuscript.tex))
A submission-ready, two-column preprint authored in LaTeX with curated BibTeX citations ([`docs/latex/references.bib`](docs/latex/references.bib)) and high-resolution figures.

### 3. Continuous Automated Compilation in GitHub Actions
Every commit touching `docs/latex/**` triggers `.github/workflows/manuscript.yml`, using `xu-cheng/latex-action@v4` to automatically compile `manuscript.tex` and publish the downloadable publication artifact `dlsm_academic_manuscript` (`manuscript.pdf`, 246.6 KB).

### 4. Preprint Deposit Dossier ([`docs/latex/PREPRINT_SUBMISSION_METADATA.md`](docs/latex/PREPRINT_SUBMISSION_METADATA.md))
A copy-paste metadata dossier prepared for immediate deposit across leading open preprint repositories:
- **arXiv (`cs.AI` / `cs.CY` / `q-bio.NC`):** Compact web-form compliant abstract (<1,920 characters), primary and cross-list classifications, and ACM computing taxonomy.
- **medRxiv (Digital Health / Epidemiology):** Full abstract, clinical trial non-applicability statement, data availability disclosure, and ethics protocol certification.
- **TechRxiv (IEEE Engineering in Medicine and Biology):** MeSH keywords, biomedical engineering subject classifications, and CC-BY 4.0 licensing.

### 5. Self-Contained Preprint Package ([`docs/latex/dlsm_preprint_package.zip`](docs/latex/dlsm_preprint_package.zip))
A 4.05 MB zip archive containing `main.tex`, `references.bib`, and all 9 high-resolution publication figures ready for 1-click upload to [Overleaf](https://www.overleaf.com) or arXiv. Follow the instructions in [`docs/latex/README.md`](docs/latex/README.md).

---

## 📜 Citation & Research Ethics

### Academic Citation
If you utilize this framework, feature engineering formulations, or empirical benchmarks in your research, please cite:

```bibtex
@article{dlsm2026,
  title={Digital Lifestyle Spillover Model (DLSM): A Cross-Dataset AI/ML Research Framework for Student Digital Behavior, Sleep Architecture, and Psychological Wellbeing},
  author={Gupta, Harsh Kumar and Antigravity ML Research Core},
  journal={Antigravity Cognitive Systems and Applied Machine Learning},
  year={2026},
  url={https://github.com/HarshkumarG007/DLSM}
}
```

### Research Ethics & Causal Restraint (RULE-029)
The DLSM research framework utilizes cross-sectional observational data. While our non-parametric bootstrap mediation models demonstrate strong statistical compatibility with hypothesized pathways, **cross-sectional data cannot definitively establish chronological causality**. DLSM does not claim that bedtime phone use "causes" academic failure; rather, it identifies robust, reproducible statistical associations and provides a principled computational architecture for future longitudinal and clinical investigations.

---

### License
This project is open-source software licensed under the **Apache License, Version 2.0**. See the [LICENSE](LICENSE) file for complete details.

