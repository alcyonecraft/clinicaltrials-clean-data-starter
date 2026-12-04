#!/usr/bin/env python3
"""MIT Starter: Classify ClinicalTrials.gov whyStopped reasons & summarize sample cohort."""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd


def classify_stop_reason(status: str, reason: str) -> str:
    if status not in ("TERMINATED", "WITHDRAWN"):
        return "Completed"
    r = (reason or "").lower()
    if not r.strip():
        return "Other/Unspecified"
    if any(k in r for k in ("covid", "pandemic", "sars-cov", "lockdown")):
        return "COVID-19"
    if any(k in r for k in ("accrual", "recruit", "enroll", "slow", "insufficient participant", "lack of subject")):
        return "Accrual/Recruitment"
    if any(k in r for k in ("futility", "efficacy", "lack of benefit", "interim analysis", "did not meet", "no difference")):
        return "Efficacy/Futility"
    if any(k in r for k in ("safety", "adverse", "toxic", "dsmb", "side effect", "harm", "death")):
        return "Safety/Toxicity"
    if any(k in r for k in ("fund", "budget", "financial", "sponsor", "business", "strategic", "decision", "commercial")):
        return "Funding/Sponsor/Business"
    return "Other/Unspecified"


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize bundled 1,000-trial starter sample.")
    parser.add_argument("--input", type=Path, default=Path("examples/clinicaltrials_sample_1000.csv"))
    args = parser.parse_args()
    df = pd.read_csv(args.input)
    df["classified_reason"] = [classify_stop_reason(s, str(r) if pd.notna(r) else "") for s, r in zip(df["overall_status"], df["why_stopped"])]
    print(f"Loaded {len(df):,} sample trials")
    print(df["classified_reason"].value_counts().to_string())


if __name__ == "__main__":
    main()
