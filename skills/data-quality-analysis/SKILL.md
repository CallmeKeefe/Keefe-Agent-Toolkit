---
name: data-quality-analysis
description: Assess structured datasets and analytical outputs for freshness, completeness, validity, duplication, grain, joins, bias, and reproducibility before drawing conclusions.
---

# Data Quality Analysis

## Objective
Determine whether data is fit for a specific decision before analyzing trends or recommending actions.

## Procedure
1. Define the decision, target population, unit of analysis, time window, and required level of precision.
2. Identify source systems, ownership, extraction time, refresh cadence, schema, and transformation steps.
3. Verify row grain, primary keys, uniqueness, duplicate behavior, and join cardinality.
4. Measure missingness, invalid values, outliers, inconsistent units, timezone issues, and category drift.
5. Check freshness, late-arriving data, backfills, and whether the observation window is complete.
6. Compare totals and distributions against trusted controls or prior periods where meaningful.
7. Inspect selection bias, survivorship bias, sampling limitations, and coverage gaps.
8. Document cleaning rules and quantify how they change the dataset.
9. Only then calculate metrics, segment results, and explain uncertainty.

## Required output
- Dataset, source, time range, grain, and freshness.
- Quality checks with numerator, denominator, and results.
- Known limitations and potential bias.
- Transformations and reproducibility details.
- Fitness-for-purpose conclusion and unresolved risks.

## Guardrails
- Do not silently drop missing or anomalous records.
- Do not infer causality from correlation or descriptive trends.
- Do not invent data lineage or source freshness.
- Protect personal and sensitive information; minimize exposure in samples and logs.
- Separate measured values from estimates and assumptions.
