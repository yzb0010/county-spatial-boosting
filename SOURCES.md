# Sources and attribution

- Pouria Ramazi, Zeinab Maleki, Hadi Fazelinia and Arezoo Haratian. [USA covid-19 data](https://doi.org/10.6084/m9.figshare.12986069), Figshare. The [dataset record](https://figshare.com/articles/dataset/USA_covid-19_data/12986069) lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and two versions. The precise historical download was not recorded in this snapshot. The DOI is for the dataset as a whole.
- Haratian et al. (2021). [Dataset of COVID-19 outbreak and potential predictive features in the USA](https://doi.org/10.1016/j.dib.2021.107360).
- NOAA National Centers for Environmental Information. [Climate at a Glance, County Mapping](https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/). Annual county climate summaries for 2020 supplemented the source weather records.
- Bao et al. (2025). [A framework for modeling county-level COVID-19 transmission](https://doi.org/10.3389/fpubh.2025.1608360). Preceding county database and study period.

## Processing

The analysis starts from an aggregated county file. Alaska, Hawaii, the District of Columbia and Lexington city, Virginia (51678), are excluded. The last exclusion reflects incomplete weather records. The county table selects analysis columns, preserves source predictor scales, pads FIPS codes and adds outcome rates per 100,000. The folds and fitted predictions were generated for the present study. These changes were made by the study team and do not imply endorsement by the original data providers.

The source dataset license applies to its covered material. The code and outputs have no additional license grant in this draft.
