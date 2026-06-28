# Key Findings — Hospital Readmission Analysis

**Project:** Hospital Administration Case Study · Novartis  
**Analyst:** Om · M.Sc. with Distinction, Royal Holloway, University of London  
**Tool:** Microsoft Excel (COUNTIFS, AVERAGEIFS, CORREL, SUMPRODUCT, Named Ranges)  
**Dataset:** 66,587 patient encounters · [Source: Kaggle](https://www.kaggle.com/datasets/shivavashishtha/hospital-administration-data/)

---

## Overall Picture

| Metric | Value |
|--------|-------|
| Total encounters analysed | 66,587 |
| Overall 30-day readmission rate | **46.2%** |
| Patients readmitted | 30,764 |
| Average length of stay | 4.4 days |
| Patients on diabetic medication | 76.9% (51,205) |
| Estimated annual readmission cost | **~$461 million** |

---

## Finding 1 — Prior Emergency Visits (CRITICAL)

The single strongest predictor of readmission in the dataset.

| Prior Emergency Visits | Patient Count | Readmission Rate |
|------------------------|---------------|-----------------|
| 0 | 51,244 | 44.0% |
| 1 | 9,038 | 56.2% |
| 2 | 3,282 | 66.5% |
| 3 | 1,396 | 73.9% |
| 4+ | 1,627 | **84.2%** |

**Excel formula used:**
```excel
=AVERAGEIFS(n_Readmitted, n_Emer, ">="&4) * 100
```
**Correlation:** `=CORREL(n_Emer, n_Readmitted)` → r = 0.11 (significant at p<0.001)

**Insight:** Each additional prior emergency visit adds ~10 percentage points to readmission risk. Patients with 4+ visits are nearly twice as likely to be readmitted than baseline.

---

## Finding 2 — Prior Inpatient History (CRITICAL)

Second strongest predictor — mirrors the emergency visit pattern.

| Prior Inpatient Stays | Patient Count | Readmission Rate |
|-----------------------|---------------|-----------------|
| 0 | 44,146 | 38.7% |
| 1 | 12,790 | 54.4% |
| 2 | 4,988 | 65.1% |
| 3 | 2,306 | 69.7% |
| 4+ | 2,357 | **79.7%** |

**Insight:** Any prior inpatient history is a red flag. The 4+ group exceeds 79% readmission — these patients require active case management, not standard discharge.

---

## Finding 3 — Medical Specialty (HIGH)

| Specialty | Readmission Rate |
|-----------|-----------------|
| Vascular Surgery | **55.7%** |
| Nephrology | **55.1%** |
| General Internal Medicine | ~47% |
| Orthopedics | Lowest rates (benchmark) |

**Insight:** Standard discharge protocols are insufficient for Nephrology and Vascular Surgery. Specialty-specific 30-day care bundles are needed.

---

## Finding 4 — Comorbidity (HIGH)

| No. of Diagnoses | Avg Stay (Days) | Readmission Rate |
|------------------|-----------------|-----------------|
| 1 | 2.4 | 25.4% |
| 3 | 2.8 | 35.9% |
| 5 | 3.8 | 36.9% |
| 7 | 4.0 | 46.4% |
| 9 | 5.0 | **50.6%** |

**Insight:** Patients with 9 diagnoses are **2× more likely** to be readmitted than single-diagnosis patients. High comorbidity patients need a dedicated care coordinator.

---

## Finding 5 — Diabetes (MEDIUM)

| Group | Patients | Readmission Rate |
|-------|----------|-----------------|
| On diabetic medication | 51,205 (76.9%) | **48.0%** |
| No diabetic medication | 15,382 (23.1%) | 40.3% |
| Medication changed during stay | — | **48.6%** |
| Medication unchanged | — | 44.1% |

**Insight:** 76.9% of all patients are on diabetic medication. Even a 1 pp improvement in this group prevents ~512 readmissions annually. Medication changes signal instability and should trigger post-discharge pharmacist review.

---

## Finding 6 — Primary Diagnosis (MEDIUM)

| ICD-9 | Diagnosis | Avg Prior Inpatient | Readmission Rate |
|-------|-----------|--------------------|--------------------|
| 491 | COPD / Chronic Bronchitis | 0.99 | **60.0%** |
| 428 | Heart Failure | 0.95 | **59.0%** |
| 250 | Diabetes Mellitus | 0.90 | 51.0% |
| 486 | Pneumonia | 0.59 | 48.0% |
| 414 | Coronary Artery Disease | 0.36 | 42.0% |

**Excel formula used (wildcard ICD-9 matching):**
```excel
=COUNTIFS(n_Diag1, "428*")
=AVERAGEIFS(n_Readmitted, n_Diag1, "491*") * 100
```

**Insight:** COPD and Heart Failure patients are revolving-door readmissions. Community disease management programmes — not just in-hospital care — are needed.

---

## Finding 7 — Medications vs Length of Stay (MEDIUM)

| Medications | Avg Stay |
|-------------|----------|
| 1–5 | 2.3 days |
| 11–15 | 4.0 days |
| 21–25 | 6.1 days |
| 26+ | **7.3 days** |

**Excel formula:** `=CORREL(n_Meds, n_LOS)` → **r = 0.47** (moderate-strong positive)

**Insight:** More medications reflect greater illness complexity — this is a patient acuity signal, not medication causing longer stays.

---

## Finding 8 — Social Determinants (ADVANCED)

| Race | Low Emergency History | High Emergency History (2+) | Gap |
|------|----------------------|---------------------------|-----|
| Hispanic | 39.2% | **75.9%** | +36.7 pp |
| Caucasian | 46.1% | **74.6%** | +28.5 pp |
| African American | 44.8% | **69.3%** | +24.5 pp |

**Excel formula (SUMPRODUCT intersectional):**
```excel
=SUMPRODUCT((n_Race="Hispanic")*(n_Emer>=2)*(n_Readmitted=1)) /
 SUMPRODUCT((n_Race="Hispanic")*(n_Emer>=2)*(n_Readmitted>=0)) * 100
```

**Insight:** Emergency visit history amplifies readmission risk across ALL racial groups. Screening should be universal.

---

## Finding 9 — Financial Impact (ADVANCED)

| Scenario | Readmissions | Annual Cost | Annual Saving |
|----------|-------------|-------------|---------------|
| Baseline | 30,764 | **$461,460,000** | — |
| 10% reduction | 27,688 | $415,314,000 | **$46.1M** |
| 20% reduction | 24,611 | $369,168,000 | **$92.3M** |
| 30% reduction | 21,535 | $323,022,000 | **$138.4M** |

*Assumption: $15,000 per readmission (US CMS benchmark). Change in cell B10 of A1 · Financial Impact sheet to model different assumptions.*

---

## Finding 10 — Data Quality Gap

> **96.8% of weight values are missing.**  
> Only 2,133 of 66,587 records have valid weight data.  
> This prevents weight-based risk stratification entirely.  
> **Immediate action:** Make weight a mandatory field in the electronic admission form.

---

## Top 5 Recommendations

| Priority | Intervention | Est. Annual Saving |
|---|---|---|
| 🔴 P1 | Intensive follow-up for 2+ prior emergency or inpatient visit patients | ~$46–76M |
| 🔴 P2 | Specialty bundles — Nephrology & Vascular Surgery | ~$18M |
| 🔴 P2 | Care coordinators for 7+ diagnosis patients | ~$22M |
| 🟠 P3 | Pharmacist review on every diabetic medication change | ~$12M |
| 🟠 P3 | Community pathways for COPD & Heart Failure | ~$15M |

---

*Full analysis with formulas, charts, and conditional formatting in [`outputs/Hospital_Readmission_Excel_Analysis.xlsx`](../outputs/Hospital_Readmission_Excel_Analysis.xlsx)*
