# Data dictionary

The common key is the five-character county FIPS code. The county table preserves the original column names other than FIPS and the two derived rates. Retain the source units unless an explicit conversion is listed. Each training fold supplied its own means and standard deviations for predictor standardization.

## County identifiers and outcomes

| Field | Definition |
|---|---|
| FIPS | Zero-padded county or county-equivalent code |
| county_name, state_name | Geographic names |
| latitude, longitude | County coordinates in decimal degrees |
| covid_19_confirmed_cases, covid_19_deaths | Cumulative reported counts during the study period |
| case_rate, death_rate | Count divided by total_population and multiplied by 100,000. Both outcomes used log(1 + rate) in the primary fits. |

## Predictors in Table S1 order

| Source field | Meaning and stored scale | Before standardization |
|---|---|---|
| total_population | Residents | ln(x) |
| population_density | Residents per square mile | ln(x) |
| percent_diabetes | Diabetes, percent | x |
| percent_smokers | Smoking, percent | x |
| median_household_income | Median household income, US dollars | ln(x) |
| percent_insured | Insured, percent | x |
| hospital_beds_ratio | Hospital beds per resident | ln(1 + 1000x) |
| female_percent | Female share, stored as a fraction and displayed as a percentage in S1 | x |
| less_than_high_school_diploma | Less than high school, percent | x |
| some_college_or_higher | Some college or higher, percent | x |
| airport_distance | Airport distance, source scale | ln(x) |
| meat_plants | Meat plants, count | ln(1 + x) |
| Temperature | Annual county temperature, source scale | x |
| Precipition | Annual precipitation, original field spelling and scale | x |
| gdp_per_capita | County GDP per capita in the supplied data units | ln(x) |
| icu_beds_ratio | ICU beds per resident | ln(1 + 1000x) |
| old_age | Residents aged 65 or older, percent | x |

## Folds and predictions

County, State and Block denote random county, state holdout and spatial block validation. Fold labels 1–5 identify the test partition within a design. Join each prediction's FIPS to the column named by its design. Outcome values are case_rate or death_rate. All predictions and observations use rates per 100,000. The observed field supplies the outcome for scoring only.

Boosted_SAR, Boosted_SEM, Random_Forest, XGBoost, GB, SAR, SEM and OLS are full predictions. Boosted spatial predictions use the primary closed-form estimator. Ref_SAR uses the training-fold mean of the transformed outcome in place of the local mean. Ref_SEM sets the local residual correction to zero. The fitted model stays fixed in each full–reference pair. The neighborhood gain equals the absolute error of the reference minus that of the full prediction. A positive value indicates improvement. Table 3 averages these differences either equally or in proportion to county population.
