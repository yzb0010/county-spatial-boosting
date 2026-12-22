# Boosted spatial regression for county-level COVID-19

These materials reproduce the main error summaries in *Boosted Spatial Regression for County-Level COVID-19 Case and Mortality Rates: Predictive Gains and the Role of Neighborhood Information*. They cover 3,106 counties and county equivalents in the 48 contiguous US states from 1 March through 16 September 2020.

## Reproduce the tables

Use Python 3.9 or newer, with no additional dependencies. From the repository root run

```sh
python scripts/verify_tables.py
```

The script validates county identifiers, outcome rates, group sizes and state holdouts. It regenerates the following outputs from the saved out-of-fold predictions.

- [Table 2](results/table2.csv) gives mean absolute error (MAE) for eight models.
- [Table 3](results/table3.csv) compares the neighborhood gain in spatial block validation under equal county weights and population weights.
- [Mean signed errors](results/signed_errors.csv) gives prediction minus observation for the eight primary models in Tables S3a and S3b.

For example, in spatial block validation, the boosted SEM case-rate MAE is 804.2 per 100,000. Its mortality neighborhood gain is −0.45 with equal county weights and −12.48 with population weights.

## Scope

This repository supports verification of scores from saved predictions. Model fitting, resampling for uncertainty intervals, tuning and figure generation require the original R workflow, which is outside this snapshot. No individual records are included.

## Inputs

- [counties.csv](data/counties.csv) contains 3,106 rows with identifiers, county coordinates, cumulative counts, rates and the 17 predictors on their source scales. Read FIPS as text to preserve leading zeros.
- [folds.csv](data/folds.csv) contains the three five-fold test assignments shared by both outcomes and all models.
- [predictions.csv](data/predictions.csv) contains one row for each county, validation design and outcome, with eight primary predictions and two reference predictions. The 18,636 rows exclude the conditional mortality and sensitivity analyses.

See the [data dictionary](data/README.md) and [source and attribution notes](SOURCES.md). The original statistical analysis used R. This Python script is an independent calculation of the reported summary statistics.
