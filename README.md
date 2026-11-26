# 🤖 Necessary & Sufficient Conditions for Students' Generative-AI Adoption
### Combining PLS-SEM, Necessary Condition Analysis (NCA) and cIPMA on an extended UTAUT2 model

**Research paper** · HUTECH University, Ho Chi Minh City · 2026
**Authors:** Nguyễn Đức Vinh, **Phan Xuân Dương**, Lê Nhật Tùng, Bùi Danh Hường

📄 [Read the full paper (Vietnamese, PDF)](paper/paper.pdf)

---

## 📌 Table of Contents
- [Overview](#-overview)
- [Research Questions](#-research-questions)
- [Research Model](#-research-model)
- [Data](#-data)
- [Methodology](#-methodology)
- [Key Results](#-key-results)
- [Practical Implications](#-practical-implications)
- [Repository Structure](#-repository-structure)
- [Tech Stack](#-tech-stack)
- [My Contribution](#-my-contribution)

---

## 📖 Overview
Generative-AI tools such as **ChatGPT, Gemini and Copilot** are now part of how university students study. Most adoption studies only ask *which factors increase* intention to use them (**sufficiency logic**, via regression/SEM). This project also asks *which factors must be present at all* (**necessity logic**): a factor can have a weak average effect but still act as a bottleneck — without it, high intention never appears.

We surveyed **328 Vietnamese university students** and combined three techniques:
- **PLS-SEM** → which factors drive intention & usage on average,
- **NCA** → which factors are *necessary* conditions and the minimum level required,
- **cIPMA** → where universities should intervene first (importance × performance × necessity).

## ❓ Research Questions
| | Question |
|---|---|
| **RQ1** | Which UTAUT2 (+Trust) factors have a significant *sufficient* effect on behavioral intention (BI) and use behavior (UB)? |
| **RQ2** | Which factors are *necessary* conditions for BI and UB, and what minimum level is required (bottleneck analysis)? |
| **RQ3** | What intervention priorities does cIPMA suggest for university AI policy and AI-literacy training? |

## 🧩 Research Model
Extended **UTAUT2** with 7 exogenous constructs + **Trust in Generative AI (TR)**, 9 constructs and 32 indicators in total.

<img src="figures/research_model.png" width="800" alt="Research model" />

`PE` Performance Expectancy · `EE` Effort Expectancy · `SI` Social Influence · `FC` Facilitating Conditions · `HM` Hedonic Motivation · `HB` Habit · `TR` Trust · `BI` Behavioral Intention · `UB` Use Behavior

## 🗂 Data
- **Instrument:** online questionnaire (Google Forms), 5-point Likert scales; UB measured as 5-level usage frequency.
- **Collection:** 02/10/2026 – 07/11/2026, non-probability convenience + snowball sampling, mainly HUTECH students.
- **Cleaning pipeline** (`code/preprocess_survey.py`): 523 responses → screening (consent, student, 18+, used GenAI) → attention checks → straight-lining removal → **328 valid responses (62.7%)**.
- Sample size exceeds the G*Power minimum (135) and the inverse square-root minimum (~155).
- Only the **cleaned, anonymous** dataset is published (`data/survey_clean_n328.csv`).

## 🔬 Methodology
1. **PLS-SEM (SmartPLS 4):** measurement model (loadings, Cronbach's α, CR, AVE, Fornell–Larcker, HTMT) → structural model (VIF, β, R², f², SRMR), bootstrapping **5,000 subsamples**.
2. **Common-method bias:** Harman's single-factor test + full collinearity VIF.
3. **NCA:** CE-FDH and CR-FDH ceiling lines, effect size *d* ≥ 0.10 with *p* < 0.05 (**10,000 permutations**), bottleneck tables for BI = 80–100%.
4. **cIPMA:** combines importance (total effects), performance (0–100 rescaled scores) and necessity, target BI = 85%.
5. **Robustness:** 6 demographic/context control variables (gender, year, IT major, usage duration, paid account, university AI policy).

## 📊 Key Results

### Measurement model — all criteria met
| Criterion | Result | Threshold |
|---|---|---|
| Outer loadings | 0.852 – 0.918 | ≥ 0.708 |
| Cronbach's α | 0.879 – 0.927 | ≥ 0.70 |
| Composite reliability | 0.925 – 0.948 | ≥ 0.70 |
| AVE | 0.761 – 0.822 | ≥ 0.50 |
| HTMT (max) | 0.767 | < 0.85 |
| SRMR | 0.037 | < 0.08 |

### Structural model (PLS-SEM, bootstrapping 5,000)
<img src="figures/path_coefficients.png" width="600" alt="Path coefficients" />

| Path | β | p | Result |
|---|---|---|---|
| PE → BI | **0.331** | < 0.001 | ✅ Supported |
| HB → BI | **0.233** | < 0.001 | ✅ Supported |
| EE → BI | **0.214** | < 0.001 | ✅ Supported |
| HB → UB | **0.401** | < 0.001 | ✅ Supported |
| BI → UB | **0.281** | < 0.001 | ✅ Supported |
| TR → UB | 0.117 | 0.031 | ⚠️ Weakly supported |
| SI, FC, HM, TR → BI · FC → UB | — | > 0.05 | ❌ Not supported |

The model explains **63.6% of the variance in BI** and **55.8% in UB**.

### Necessary Condition Analysis
| Outcome | Necessary conditions (d ≥ 0.10, p < 0.05) |
|---|---|
| **BI** | **PE** (d = 0.375), **FC** (0.348), **HM** (0.322) → large · SI (0.190), EE (0.129) → medium |
| **UB** | **HB** (d = 0.123) → medium. BI is *not* necessary for UB |

💡 **Key insight:** FC, SI and HM have **no significant effect in PLS-SEM, yet they are necessary conditions** for intention. Using SEM alone would wrongly label them as unimportant. For BI to reach 100%, PE must reach ~69% of its range.

### cIPMA — priorities for intervention (target BI = 85%)
<img src="figures/cipma_bi.png" width="700" alt="cIPMA map" />

| Factor | Importance | Performance | Necessary? | % students below minimum |
|---|---|---|---|---|
| PE | 0.331 | 77.8 | ✅ (large) | 3.7% |
| EE | 0.214 | 75.4 | ✅ (medium) | 5.2% |
| FC | 0.062 | 76.2 | ✅ (large) | **15.9%** |
| SI | −0.031 | 72.7 | ✅ (medium) | 8.2% |
| HM | 0.080 | 74.3 | ✅ (large) | 6.4% |

## 🎯 Practical Implications
1. **AI-literacy training** to raise PE & EE: using AI for the right tasks, writing prompts, verifying output.
2. **Secure baseline facilitating conditions (FC):** support channels and basic know-how. FC is a bottleneck for 15.9% of students.
3. **Clear university AI policy** to strengthen social influence (SI). Students at universities that allow or encourage AI show higher intention (β = 0.190).

## 📁 Repository Structure
```bash
.
├── paper/paper.pdf                    # Full research paper (Vietnamese)
├── data/
│   ├── survey_clean_n328.csv          # Cleaned survey data (N = 328)
│   ├── construct_scores_0_100_for_nca.csv
│   └── nca_input_scores.xlsx          # Latent scores used for NCA
├── code/
│   ├── preprocess_survey.py           # Screening, attention checks, straight-lining filter
│   └── cipma_importance_performance.py# Importance–performance computation
├── results/
│   ├── pls-sem/                       # SmartPLS outputs: algorithm, bootstrapping, cIPMA, control variables
│   └── nca/                           # NCA with 10,000 permutations for BI and UB
├── figures/                           # Research model, path coefficients, p-values, cIPMA map
└── smartpls/                          # SmartPLS 4 workspace (project files)
```

## 🛠 Tech Stack
![SmartPLS](https://img.shields.io/badge/SmartPLS_4-1F6FB2?style=for-the-badge) ![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54) ![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white) ![Google Forms](https://img.shields.io/badge/Google_Forms-7248B9?style=for-the-badge&logo=googleforms&logoColor=white) ![LaTeX](https://img.shields.io/badge/latex-%23008080.svg?style=for-the-badge&logo=latex&logoColor=white)

## 👤 My Contribution
Co-author (2nd author). Worked on survey data preprocessing, PLS-SEM / NCA / cIPMA analysis in SmartPLS 4 and the Python importance–performance computation.
