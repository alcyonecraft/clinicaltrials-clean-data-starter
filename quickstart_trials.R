#!/usr/bin/env Rscript
# MIT Starter (R): Phase II-IV early termination breakdown on bundled 1,000-trial sample
df <- read.csv("examples/clinicaltrials_sample_1000.csv", stringsAsFactors = FALSE)
print(table(df$phase_group, df$overall_status))
