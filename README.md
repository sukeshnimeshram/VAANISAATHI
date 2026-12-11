# VaaniSaathi: Stuttering-Aware Speech Recognition Framework

Final-year major project. A pretrained Whisper model produces baseline transcripts,
and a rule-based text module handles disfluencies (repetitions, part-word
repetitions, fillers). Baseline vs processed output is compared using WER and CER.
Optional extension: LoRA fine-tuning of Whisper-small on a stuttered-speech subset.

> Status: in progress. No improvement is assumed in advance; results will be reported as measured.

## Pipeline
Audio -> Preprocessing (mono, 16 kHz) -> Whisper baseline -> Rule-based cleanup -> WER / CER evaluation

## Structure
- `src/cleanup.py`    rule-based disfluency cleanup
- `src/transcribe.py` Whisper baseline transcripts + timing
- `src/evaluate.py`   WER / CER with JiWER
- `tests/`            unit tests (`pytest`)
- `data/`             datasets (not committed; see dataset licenses)
- `results/`          metrics, graphs
- `notebooks/`        Colab notebooks

## Quick start
```bash
pip install -r requirements.txt
pytest
python -m src.cleanup
python -m src.transcribe data/raw/clips results/transcripts.csv --model openai/whisper-small
python -m src.evaluate results/transcripts.csv   # after filling the 'reference' column
```

## Roadmap
- [x] Project setup, cleanup module, evaluation script
- [ ] Dataset access (FluencyBank, UCLASS)
- [ ] Baseline WER/CER
- [ ] Rule refinement on dev subset, final test on unseen subset
- [ ] (Optional) LoRA fine-tuning
- [ ] (Optional) Gradio demo
- [ ] Report, results, limitations

## Ethics
Public datasets are used under their licenses. Any self-recorded audio is collected with informed consent.
