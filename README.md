<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=26&pause=1000&color=217346&center=true&vCenter=true&width=700&lines=Hospital+Readmission+Analysis;Microsoft+Excel+%7C+Data+Analytics;COUNTIFS+%7C+AVERAGEIFS+%7C+CORREL+%7C+SUMPRODUCT" alt="Typing SVG" />

<br/>

# 🏥 Hospital Readmission Analysis
### *An End-to-End Data Analysis in Microsoft Excel*

<br/>

[![Excel](https://img.shields.io/badge/Tool-Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)](https://microsoft.com/excel)
[![Domain](https://img.shields.io/badge/Domain-Healthcare_Analytics-0078D4?style=for-the-badge&logo=health&logoColor=white)]()
[![Type](https://img.shields.io/badge/Type-Descriptive_Analysis-E8722B?style=for-the-badge)]()
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)]()

<br/>

[![Sheets](https://img.shields.io/badge/Analysis_Sheets-22-1F3864?style=flat-square)]()
[![Formulas](https://img.shields.io/badge/Live_Excel_Formulas-503-217346?style=flat-square)]()
[![Records](https://img.shields.io/badge/Patient_Records_Analysed-66%2C587-E8722B?style=flat-square)]()
[![Questions](https://img.shields.io/badge/Questions_Answered-18-0078D4?style=flat-square)]()

<br/>

> 📌 **Scenario:** Novartis Hospital Administration flagged a spike in 30-day patient readmissions.  
> 🎯 **Task:** Analyse 66,587 patient encounters to identify *who* is being readmitted, *why*, and *what to do about it.*  
> 📊 **Deliverable:** A 22-sheet Excel workbook using COUNTIFS, AVERAGEIFS, CORREL, SUMPRODUCT, Named Ranges, Conditional Formatting, and a live Financial Scenario Model.

<br/>

[📥 Download the Excel File](#-download-the-workbook) · [🔑 Key Findings](#-key-findings) · [📊 Excel Techniques](#-excel-techniques-used) · [📂 Workbook Guide](#-workbook-structure)

</div>

---

## 🎯 Business Problem

The hospital's administration team is concerned about a rising number of patients being readmitted within 30 days of discharge. Each unnecessary readmission represents:

- A **quality of care failure** for the patient
- An estimated **~$15,000** in additional hospital costs
- A **regulatory compliance risk** under healthcare standards
- An **avoidable burden** on hospital resources

**This analysis answers three core questions:**

```
1. WHO  — Which patients are most at risk of readmission?
2. WHY  — Which clinical and demographic factors drive readmission?
3. WHAT — What targeted interventions can reduce readmission rates?
```

---

## 📊 Dataset Overview

| Attribute | Detail |
|-----------|--------|
| **Source** | [Kaggle — Hospital Administration Data](https://www.kaggle.com/datasets/shivavashishtha/hospital-administration-data/) |
| **Size** | 66,587 patient encounters · 48 features |
| **Target variable** | `readmitted` — 1 if readmitted within 30 days, 0 if not |
| **Overall readmission rate** | **46.2%** of all encounters |
| **Time period** | Single hospital system (Novartis) |

**Key columns used in the Excel analysis:**

| Column | What it contains |
|--------|-----------------|
| `age` | Age bracket e.g. `[70-80)` |
| `time_in_hospital` | Length of stay in days |
| `medical_specialty` | Admitting physician's specialty |
| `num_lab_procedures` | Lab tests performed during stay |
| `num_medications` | Distinct medications prescribed |
| `number_emergency` | Emergency visits in prior year |
| `number_inpatient` | Inpatient stays in prior year |
| `diag_1` | Primary diagnosis (ICD-9 code) |
| `diabetesMed` | Whether diabetic medication was prescribed |
| `change` | Whether diabetic medication was changed |
| `readmitted` | **Target: 1 = readmitted within 30 days** |

---

## 🔑 Key Findings

### 🔴 Critical Risk Factors

| Finding | Readmission Rate | Baseline | Gap |
|---------|-----------------|----------|-----|
| 4+ Prior Emergency Visits | **84.2%** | 44.0% | +40 pp |
| 4+ Prior Inpatient Stays | **79.7%** | 38.7% | +41 pp |
| Vascular Surgery patients | **55.7%** | 46.2% | +9.5 pp |
| Nephrology patients | **55.1%** | 46.2% | +8.9 pp |
| 9 Comorbid Diagnoses | **50.6%** | 25.4% | 2× rate |

### 🟠 Medium Risk Factors

| Finding | Detail |
|---------|--------|
| Diabetic patients | 48.0% vs 40.3% non-diabetic — 7.7 pp higher, affects 76.9% of patients |
| Medication change during stay | 48.6% vs 44.1% — signals disease instability |
| COPD (ICD-9: 491) | 60.0% readmission — highest among top diagnoses |
| Heart Failure (ICD-9: 428) | 59.0% readmission — revolving-door chronic condition |
| Patients aged 70–90 | ~48% readmission — highest age-related risk |
| Any prior outpatient visits | Jumps from 43.8% (0 visits) to ~59% (1+ visits) |

### 📊 Correlations (measured using Excel's CORREL function)

| Relationship | Pearson r | Strength |
|---|---|---|
| Medications prescribed ↔ Length of Stay | **r = 0.47** | Moderate-strong positive |
| Emergency visits ↔ Readmission | r = 0.11 | Significant (n=66,587) |
| Inpatient history ↔ Readmission | r = 0.19 | Moderate positive |
| Lab procedures ↔ Readmission | r = 0.04 | Weak linear (non-linear pattern) |

### 💰 Financial Impact

> Using the US benchmark of **$15,000 per readmission**, the estimated annual readmission cost is **~$461 million**.  
> A 20% reduction in readmissions → **~$92 million saved annually.**

The `A1 · Financial Impact` sheet contains a **live what-if scenario model** — change the cost per readmission cell and all five scenarios update automatically.

---

## 📊 Excel Techniques Used

> Every number in every analysis sheet is calculated by a **live Excel formula** pulling directly from the Raw_Data sheet. Nothing is hard-coded.

### Functions

| Function | How it's used |
|----------|--------------|
| `COUNTIFS` | Count patients matching multiple conditions e.g. age group + readmitted |
| `AVERAGEIFS` | Average of a metric (LOS, readmission rate) across multiple conditions |
| `CORREL` | Pearson correlation coefficient between two columns e.g. `=CORREL(n_Meds, n_LOS)` |
| `SUMPRODUCT` | Multi-condition intersectional analysis — e.g. Race × Emergency visits × Readmission |
| `IFERROR` | Prevents #DIV/0! and #N/A errors across all formula tables |
| `IF` | Maps display labels to raw data values e.g. "On Diabetic Medication" → "Yes" |
| Wildcard `"*"` | ICD-9 sub-code matching — `=COUNTIFS(n_Diag1,"428*")` catches all Heart Failure variants |

### Formula Examples

```excel
-- Readmission rate for an age group (AVERAGEIFS on binary 0/1 field)
=AVERAGEIFS(n_Readmitted, n_Age, "[70-80)") * 100

-- Average length of stay for a specialty
=AVERAGEIFS(n_LOS, n_Spec, "Cardiology")

-- Patients in an emergency visit bucket (range criteria)
=COUNTIFS(n_Emer, ">="&4)

-- Pearson correlation: medications vs length of stay
=CORREL(n_Meds, n_LOS)

-- Intersectional analysis: Hispanic patients with 2+ emergency visits
=SUMPRODUCT((n_Race="Hispanic") * (n_Emer>=2) * (n_Readmitted=1)) /
 SUMPRODUCT((n_Race="Hispanic") * (n_Emer>=2) * (n_Readmitted>=0)) * 100

-- Wildcard match for ICD-9 sub-codes
=COUNTIFS(n_Diag1, "428*")

-- Live financial scenario (recalculates when cost assumption changes)
=ROUND($B$9 * (1 - D15/100), 0)

-- Cross-sheet formula reference
='A1 · Financial Impact'!$B$10
```

### Excel Features Applied

| Feature | Detail |
|---------|--------|
| **Named Ranges** | 17 named ranges (`n_Age`, `n_LOS`, `n_Readmitted` etc.) — formulas read like plain English |
| **Excel Tables (Ctrl+T)** | All 18 analysis tables formatted as Excel Tables — auto-filter, banded rows, structured references |
| **3-Color Conditional Formatting** | Color scale (🟢 Green → 🟡 Amber → 🔴 Red) applied to every readmission rate column |
| **Data Bars** | Applied to patient count columns for quick visual comparison |
| **Freeze Panes** | All analysis sheets freeze at row 7 — headers stay visible when scrolling |
| **Hidden Helper Columns** | Used for range-bucket formulas (e.g. lower/upper bounds for `"4+ visits"` bucket) |
| **Cross-Sheet References** | A3 · Action Plan links live to A1 · Financial Impact cost model |
| **What-If Scenario Model** | Change cost assumption in one cell → all 5 financial scenarios recalculate |

---

## 📂 Workbook Structure

```
Hospital_Readmission_Excel_Analysis.xlsx  (22 sheets)
│
├── 📄 Cover                  Formula-driven KPI cards (Total patients, Readmission rate, Avg LOS)
├── 📊 Dashboard              Executive summary — all 14 findings + 6 prioritised recommendations
├── 🗄  Raw_Data              All 66,587 patient records — source for every formula in the workbook
│
├── ── BASIC ANALYSIS ─────────────────────────────────────────────────────────
├── B1 · Age Groups           COUNTIFS + AVERAGEIFS by age bracket → bar chart
├── B2 · Specialty & LOS      AVERAGEIFS for avg stay and readmission rate per specialty
├── B3 · Emergency Visits     Range-bucket COUNTIFS + CORREL → strongest predictor found
├── B4 · Diabetes             IF-mapped COUNTIFS for diabetic vs non-diabetic groups
├── B5 · Medication Change    AVERAGEIFS comparing changed vs unchanged medication
├── B6 · Lab Procedures       Multi-criteria range AVERAGEIFS + CORREL analysis
├── B7 · Demographics         COUNTIFS by race and gender — dual table layout
├── B8 · Weight Analysis      COUNTIFS with data quality audit (96.8% missing flagged)
├── B9 · Medications vs LOS   AVERAGEIFS buckets + CORREL(n_Meds, n_LOS) = r 0.47
├── B10 · Outpatient Visits   Range-bucket AVERAGEIFS on prior outpatient history
│
├── ── MEDIUM ANALYSIS ────────────────────────────────────────────────────────
├── M1 · Comorbidity          AVERAGEIFS on number_diagnoses — 1 through 9 groups
├── M2 · Demo Interventions   Multi-metric AVERAGEIFS — labs, meds, procedures by race and age
├── M3 · Diagnosis Analysis   Wildcard COUNTIFS(n_Diag1,"428*") for ICD-9 sub-codes
├── M4 · Inpatient History    Range-bucket AVERAGEIFS + CORREL — 2nd strongest predictor
├── M5 · Medication Patterns  COUNTIFS filtering diabetic medication X-columns by dose status
│
├── ── ADVANCED ANALYSIS ──────────────────────────────────────────────────────
├── A1 · Financial Impact     Live what-if model — change cost assumption → all scenarios update
├── A2 · Social Determinants  SUMPRODUCT intersectional analysis: Race × Emergency × Readmission
├── A3 · Action Plan          10 prioritised interventions + 4-phase implementation timeline
│
└── 📋 Formula Reference      Full index of all 17 named ranges and 16 formula patterns used
```

---

## 📥 Download the Workbook

**➡️ [Click here to download the Excel file](outputs/Hospital_Readmission_Excel_Analysis.xlsx)**

Open in **Microsoft Excel** (2016 or later recommended). All formulas calculate automatically on open. No plugins or add-ins required.

> **Tip:** After opening, go to `Formulas → Name Manager` to see all 17 named ranges defined in the workbook.

---

## 📋 Questions Answered

<details>
<summary><b>🔵 Basic Level — 10 Questions</b></summary>
<br/>

| # | Question | Key Finding |
|---|----------|-------------|
| Q1 | Readmission rate by age group | Patients 70–90 → ~48%; youngest (<10) → 22% |
| Q2 | Avg length of stay by specialty | Physical Rehab longest (8.9 days); Vascular Surgery highest readmission (55.7%) |
| Q3 | Emergency visits vs readmission | 4+ visits → 84.2% readmission — strongest predictor in dataset |
| Q4 | Diabetes vs non-diabetes | Diabetic = 48.0% vs Non-diabetic = 40.3% — 7.7 pp gap |
| Q5 | Medication change impact | Changed = 48.6% vs No change = 44.1% — signals instability |
| Q6 | Lab procedures vs readmission | Non-linear peak at 61–80 labs (49.7%); CORREL r = 0.04 |
| Q7 | Race and gender breakdown | Minor differences (39–47%); clinical factors dominate |
| Q8 | Weight vs readmission | 96.8% data missing — statistically unreliable; data gap flagged |
| Q9 | Medications vs length of stay | CORREL r = 0.47; 26+ meds → 7.3 avg days vs 2.3 for 1–5 meds |
| Q10 | Prior outpatient visits | 43.8% (0 visits) jumps to ~59% for any prior outpatient visit |

</details>

<details>
<summary><b>🟢 Medium Level — 5 Questions</b></summary>
<br/>

| # | Question | Key Finding |
|---|----------|-------------|
| M1 | Comorbidity vs LOS and readmission | 9 diagnoses → 50.6% readmission vs 25.4% for 1 diagnosis — 2× difference |
| M2 | Demographics vs treatment intensity | Caucasian patients receive more avg medications; older patients have longer stays |
| M3 | Primary diagnosis vs prior utilisation | COPD = 60%; Heart Failure = 59%; wildcard ICD-9 matching used |
| M4 | Prior inpatient history | 4+ prior stays → 79.7%; every additional stay adds ~10 pp risk |
| M5 | Diabetic medication dosage patterns | Stable dose 6.5 pp lower readmission than no medication prescribed |

</details>

<details>
<summary><b>🟣 Advanced Level — 3 Questions</b></summary>
<br/>

| # | Question | Key Finding |
|---|----------|-------------|
| A1 | Financial impact modelling | ~$461M annual cost; live model — edit cost cell, all scenarios recalculate |
| A2 | Social determinants analysis | Hispanic + 2+ emergency visits = 75.9% readmission; SUMPRODUCT formula used |
| A3 | Post-discharge action plan | 10 prioritised interventions + 4-phase 24-month roadmap |

</details>

---

## 💡 Top Recommendations

| Priority | Intervention | Target Patients | Est. Annual Saving |
|---|---|---|---|
| 🔴 P1 | Intensive post-discharge monitoring for 2+ prior emergency or inpatient visits | ~7,650 | ~$46M |
| 🔴 P2 | Specialty care bundles — Nephrology & Vascular Surgery (both >55% readmission) | ~1,457 | ~$18M |
| 🔴 P2 | Dedicated care coordinators for patients with 7+ diagnoses | ~13,721 | ~$22M |
| 🟠 P3 | Pharmacist review triggered by every diabetic medication change during admission | ~51,205 | ~$12M |
| 🟠 P3 | Community disease management pathways for COPD and Heart Failure patients | Top 2 diagnoses | ~$15M |

> Full 10-intervention roadmap with implementation timeline in `A3 · Action Plan` sheet

---

## 🗂 Repository Structure

```
hospital-readmission-analysis/
│
├── 📊 README.md                                     ← Project overview (this file)
│
├── 📁 outputs/
│   └── Hospital_Readmission_Excel_Analysis.xlsx     ← ⭐ Main deliverable
│
├── 📁 data/
│   ├── data_dictionary.md                           ← All 48 columns documented
│   └── HA_Data.csv                                  ← Raw dataset (download from Kaggle)
│
├── 📁 reports/
│   └── key_findings.md                              ← Standalone written summary
│
├── 📁 scripts/                                      ← Data preparation utility only
│   └── data_loader.py                               ← Loads CSV into Excel format
│
├── requirements.txt                                 ← Python packages for data_loader.py
├── .gitignore
└── LICENSE
```

> **Note on Python:** Python was used solely as a **data loading utility** — to read the 66,587-row CSV and write it into the Excel workbook's `Raw_Data` sheet. All analysis, formulas, named ranges, conditional formatting, charts, and tables were built in **Microsoft Excel**. The `scripts/data_loader.py` file is a helper, not the project.

---

## 👤 About the Analyst

**Om Abhale**

🎓 M.Sc. Data Science and Analytics with Distinction — Royal Holloway, University of London  
💼 Internship — Paymint (FinTech · Payments Domain)  
🎯 Seeking Data Analyst & Business Analyst roles  
🔗 [LinkedIn](https://www.linkedin.com/in/om-abhale-2519441a1/)  
💻 [GitHub](https://github.com/Omii9600)

**This project demonstrates:**
- Descriptive data analysis on a real-world healthcare dataset
- Advanced Excel skills — COUNTIFS, AVERAGEIFS, CORREL, SUMPRODUCT, Named Ranges, Conditional Formatting
- Business analyst thinking — stakeholder framing, KPIs, risk prioritisation, recommendations
- Data storytelling — every finding translated into a plain-English business insight

---

## 📄 License

MIT License · Dataset credit: [Kaggle — Shiva Vashishtha](https://www.kaggle.com/datasets/shivavashishtha/hospital-administration-data/)

---

<div align="center">

⭐ **If this project helped you, consider starring the repository!**

*Primary tool: Microsoft Excel · Data prep: Python (pandas)*

</div>
