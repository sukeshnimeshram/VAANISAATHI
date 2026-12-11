"""Compute WER / CER for baseline vs processed transcripts.

Input CSV columns: id, reference, baseline, processed
Usage: python -m src.evaluate results/transcripts.csv
"""
import re
import sys
import pandas as pd
import jiwer


def normalize(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"[^\w\s']", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def score(refs, hyps):
    refs = [normalize(r) for r in refs]
    hyps = [normalize(h) for h in hyps]
    return {"WER": jiwer.wer(refs, hyps), "CER": jiwer.cer(refs, hyps)}


def main(path: str):
    df = pd.read_csv(path).fillna("")
    rows = {
        "baseline": score(df["reference"], df["baseline"]),
        "processed": score(df["reference"], df["processed"]),
    }
    table = pd.DataFrame(rows).T
    print(table.round(4))
    table.to_csv("results/metrics.csv")


if __name__ == "__main__":
    main(sys.argv[1])
