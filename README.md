# TruthLens — AI-Generated Text Detector
AI BuildFest 2026 · Track 01 (Trust & Security) · Team Tech
Live: https://truthlens-buildfest.vercel.app

Paste text → verdict (human vs AI-generated), AI probability, confidence, and transparent signals (sentence burstiness, average sentence length, lexical diversity, common AI phrases). Inference runs entirely in the browser; text never leaves the device. A model estimate for triage — not proof of authorship.

## Dataset
HC3 — Human ChatGPT Comparison Corpus (Hello-SimpleAI/HC3, CC-BY-SA-4.0, arXiv:2301.07597), subsets open_qa, wiki_csai, medicine, finance. Filtered 40–400 words, deduplicated, balanced: 6,000 rows (3,000 human / 3,000 ChatGPT) in `data/dataset.csv`. Stratified split seed 42: 4,800 train / 1,200 held-out test.

## Model
TF-IDF word 1–2 grams (8,000 features, sublinear) + Logistic Regression (C=4), trained in `train.py`, weights exported to `public/model.json` for browser inference.
Held-out test: **accuracy 95.75%, F1 (AI class) 0.9575**, confusion matrix [[575,25],[26,574]] (`model/metrics.json`).

## Adaption
Instruction-format version (1,000 rows, prompt/completion) uploaded to Adaption via the official Python SDK on 10 Dec 2026; dataset id and every step/blocker logged in `docs/adaption-log.md`. The shipped detector is the locally trained model above — Adaption usage is claimed only as logged there.

## Run
npm install && npm run dev
