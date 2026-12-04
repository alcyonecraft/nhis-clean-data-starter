#!/usr/bin/env Rscript
# MIT Starter (R): Complex survey check on bundled 1,000-row NHIS 2023-2024 sample
suppressPackageStartupMessages(library(survey))
options(survey.lonely.psu = "adjust")
df <- read.csv("examples/nhis_2023_2024_sample_1000.csv", stringsAsFactors = FALSE)
des <- svydesign(id = ~ppsu, strata = ~pstrat, weights = ~wtfa_2yr, nest = TRUE, data = subset(df, wtfa_2yr > 0))
print(svymean(~hypertension_dx + diabetes_dx + depression_dx, des, na.rm = TRUE))
