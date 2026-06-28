# Data Dictionary — Hospital Administration Dataset

**Source:** [Kaggle — Hospital Administration Data](https://www.kaggle.com/datasets/shivavashishtha/hospital-administration-data/)  
**Size:** 66,587 patient encounters · 48 columns  
**Target variable:** `readmitted` — 1 if readmitted within 30 days, 0 if not  
**Overall readmission rate:** 46.2%

---

## Identifiers

| Column | Type | Description |
|--------|------|-------------|
| `encounter_id` | int | Unique ID for each hospital encounter |
| `patient_id` | int | Unique ID for each patient (one patient can have multiple encounters) |

---

## Demographics

| Column | Type | Values | Notes |
|--------|------|--------|-------|
| `race` | str | Caucasian, AfricanAmerican, Hispanic, Asian, Other, ? | ~2.3% coded `?` |
| `gender` | str | Male, Female, Unknown/Invalid | |
| `age` | str | `[0-10)` through `[90-100)` | 10-year brackets |
| `weight` | str | `[0-25)` through `>200`, ? | **96.8% missing — coded `?`** |

---

## Clinical Stay

| Column | Type | Description |
|--------|------|-------------|
| `time_in_hospital` | int | Length of stay in days (range: 1–14) |
| `medical_specialty` | str | Admitting physician's specialty (~49% coded `?`) |
| `num_lab_procedures` | int | Number of lab tests performed during stay |
| `num_procedures` | int | Number of non-lab procedures performed |
| `num_medications` | int | Number of distinct medications prescribed |
| `number_diagnoses` | int | Total number of diagnoses entered into system |

---

## Prior Healthcare Utilisation (Previous Year)

| Column | Type | Description |
|--------|------|-------------|
| `number_outpatient` | int | Outpatient visits in the year before this encounter |
| `number_emergency` | int | Emergency visits in the year before this encounter |
| `number_inpatient` | int | Inpatient stays in the year before this encounter |

---

## Diagnosis Codes (ICD-9)

| Column | Description |
|--------|-------------|
| `diag_1` | Primary diagnosis code |
| `diag_2` | Secondary diagnosis code |
| `diag_3` | Tertiary diagnosis code |
| `diag_4` | Additional diagnosis code |
| `diag_5` | Additional diagnosis code |

**Common ICD-9 codes in this dataset:**

| Code | Diagnosis | Readmission Rate |
|------|-----------|-----------------|
| 428 | Heart Failure | ~59% |
| 491 | Chronic Bronchitis / COPD | ~60% |
| 414 | Coronary Artery Disease | ~42% |
| 410 | Myocardial Infarction | ~45% |
| 427 | Cardiac Dysrhythmia | ~44% |
| 486 | Pneumonia | ~48% |
| 250 | Diabetes Mellitus | ~51% |
| 715 | Osteoarthritis | ~35% |

---

## Medication Indicators (X1–X25)

25 columns representing diabetic medication indicators.

| Values | Meaning |
|--------|---------|
| `No` | Medication not prescribed |
| `Steady` | Prescribed, dose unchanged during stay |
| `Up` | Prescribed, dose increased during stay |
| `Down` | Prescribed, dose decreased during stay |

---

## Diabetes Management

| Column | Values | Description |
|--------|--------|-------------|
| `change` | `Ch` / `No` | Whether diabetic medication was changed during the encounter |
| `diabetesMed` | `Yes` / `No` | Whether any diabetic medication was prescribed |

---

## Target Variable

| Column | Type | Values | Description |
|--------|------|--------|-------------|
| `readmitted` | int | `1` = Yes, `0` = No | **Readmitted to hospital within 30 days of discharge** |

---

## Data Quality Summary

| Column | Issue | Scale | Impact |
|--------|-------|-------|--------|
| `weight` | 96.8% missing (`?`) | 64,454 of 66,587 rows | Cannot do weight-based risk stratification |
| `medical_specialty` | ~49% missing (`?`) | ~32,628 rows | Reduces specialty analysis coverage |
| `race` | ~2.3% missing (`?`) | ~1,535 rows | Minor impact |
| `diag_5` | Some NaN values | Small number | Not used as primary analysis variable |
