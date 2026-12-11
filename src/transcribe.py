"""Baseline transcription with pretrained Whisper + cleanup + timing.

Usage:
  python -m src.transcribe data/raw/clips results/transcripts.csv --model openai/whisper-small
Reference text is added later (manual annotation) in the 'reference' column.
"""
import argparse
import time
from pathlib import Path

import librosa
import pandas as pd
from transformers import pipeline

from src.cleanup import clean_transcript


def main(audio_dir, out_csv, model, language="en"):
    asr = pipeline("automatic-speech-recognition", model=model)
    rows = []
    for f in sorted(Path(audio_dir).glob("*.wav")):
        audio, _ = librosa.load(f, sr=16000, mono=True)
        t0 = time.time()
        text = asr({"raw": audio, "sampling_rate": 16000},
                   generate_kwargs={"language": language})["text"].strip()
        asr_time = time.time() - t0
        t1 = time.time()
        processed = clean_transcript(text)
        clean_time = time.time() - t1
        rows.append({"id": f.stem, "reference": "", "baseline": text,
                     "processed": processed,
                     "asr_time_s": round(asr_time, 3),
                     "cleanup_time_s": round(clean_time, 6)})
    pd.DataFrame(rows).to_csv(out_csv, index=False)
    print(f"Saved {len(rows)} transcripts to {out_csv}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("audio_dir")
    p.add_argument("out_csv")
    p.add_argument("--model", default="openai/whisper-small")
    p.add_argument("--language", default="en")
    a = p.parse_args()
    main(a.audio_dir, a.out_csv, a.model, a.language)
