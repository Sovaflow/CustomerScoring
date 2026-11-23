# Customer Scoring & CRM Segmentation

**Portfolio reconstruction | Python · SQL · Data Quality · Customer Analytics · CRM**

A standalone **illustrative reconstruction** of a three-dimensional customer scoring approach, based on a professional analytics project. It uses **entirely synthetic, independently generated records** and **simplified demonstration rules**. It is **not the original employer's implementation**.

## Business question

How can a business prioritize customers based on revenue contribution, relationship strength and engagement — while avoiding misleading classifications when data is missing?

## Workflow

```text
Synthetic customer data
       ↓
Data-quality checks / availability status
       ↓
Value + Loyalty + Engagement (scores 1–10)
       ↓
Low / Medium / High categories
       ↓
Actionable CRM segments + separate missing-data groups
       ↓
CSV for BI + segment summary
```

## Core concepts

- **Value:** purchase frequency, revenue and subscription tenure.
- **Loyalty:** subscription status and tenure, purchase recency and churn status.
- **Engagement:** email opens and clicks (kept distinct from *missing email data*).
- **Data availability:** `Full_Data`, `No_Purchase`, `No_Email`, `No_Activity`.
- **Business segments:** `Key_Growth`, `Growth_Potential`, `Stable`, `Passive_Loyal`, `High_Value_At_Risk`, `At_Risk_Low_Return`, `Low_Priority`, `Churned`.
- **Additional operational groups:** `Prospect`, `No_Email_Reach`, `No_Activity` — kept **outside** the eight behavioral segments.

The original concept reduced 27 potential High/Medium/Low combinations to eight practical CRM segments. This portfolio example **illustrates** the idea; it is not an exact reproduction of the original assignment of every combination.

## Run

Requires Python 3.10+. No external packages or credentials.

```bash
python -m src.generate_data
python -m src.scoring
python -m unittest discover -s tests -v
```

Outputs are created in `outputs/`: `customer_scores.csv` and `summary.json`. The sample is generated with a fixed random seed, so it is reproducible.

## Privacy / scope

> **This repository contains a simplified, independently reconstructed demonstration based on the general analytical approach of a professional project. All data is synthetic, and the field names, scoring weights, thresholds and segment allocation rules are illustrative. Employer-specific datasets, production queries, internal schemas and business results are intentionally excluded to respect confidentiality and data-protection obligations.**

The example does **not** claim that its simulated figures represent observed customer behavior, actual business impact, validated churn predictions or deployed CRM performance.

## Possible extension

Load `customer_scores.csv` into a BI tool to plot segment sizes, revenue contribution and the data-coverage breakdown.
