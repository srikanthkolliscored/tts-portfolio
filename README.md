# TTS Voiceover Portfolio

AI voiceover samples generated with **Kokoro-82M** — a fully open-source (Apache 2.0) text-to-speech model — running on CPU.

**Live demo:** https://srikanthkolliscored.github.io/tts-portfolio/

## Samples

| # | Use case | Voice | Duration |
|---|----------|-------|----------|
| 1 | Real-estate apartment listing | af_bella (US female) | 38s |
| 2 | Product advertisement | am_michael (US male) | 23s |
| 3 | Documentary narration | af_heart (US female) | 20s |

## Stack

- **Model:** [hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) — 82M-param StyleTTS2-based model
- **Python:** 3.12
- **Inference:** PyTorch, CPU only (Apple Silicon MacBook)
- **Phonemizer:** espeak-ng via misaki

## Reproduce

```bash
brew install espeak-ng
python3.12 -m venv .venv
.venv/bin/pip install kokoro soundfile
.venv/bin/python generate_samples.py
```

## Contact

Srikanth Reddy Kolli — [srikanth.kolli@sc0red.com](mailto:srikanth.kolli@sc0red.com)
