# Unstop submission — AI BuildFest 2026 (Team Tech) — DO NOT auto-submit
Form: https://unstop.com/competitions/1774417/submission/1656303 · Deadline 12 Dec 2026 12:00 IST

1. Project title: TruthLens — AI-Generated Text Detector with Transparent Signals
2. Track/problem statement: Track 01 AI for Trust & Security / PS01 Intelligent Detection of AI-Generated and Manipulated Content
3. Problem addressed: Teachers, editors and recruiters must triage submitted text but existing AI detectors are opaque black boxes; users get a score with no reasons and no honesty about uncertainty.
4. Solution: Paste text → verdict (human vs AI-generated), AI probability + confidence, and supporting signals (sentence burstiness, average sentence length, lexical diversity, common AI phrases). Inference runs entirely in the browser from exported model weights, so text stays private. Labelled as a model estimate, not proof.
5. How Adaption was used: Prepared an instruction-format dataset (1,000 prompt/completion rows: classify text as HUMAN or AI-GENERATED) and uploaded it to Adaption via the official Python SDK on 10 Dec 2026 (dataset a52331d2-7227-4525-9676-4c1b95f938ae). Import remained pending (409 on adapt estimate: dataset still importing) — full timestamped log in repo docs/adaption-log.md. Shipped detector is the locally trained model below; no Adaption training is claimed beyond the logged upload.
6. Dataset details/source: HC3 Human ChatGPT Comparison Corpus (Hello-SimpleAI/HC3, CC-BY-SA-4.0), subsets open_qa/wiki_csai/medicine/finance; filtered 40–400 words, deduplicated, balanced 6,000 rows (3,000 human / 3,000 ChatGPT); stratified split seed 42.
7. Model/training details: TF-IDF word 1–2 grams (8,000 features) + Logistic Regression. Held-out test 1,200 rows: accuracy 95.75%, F1 0.9575, confusion [[575,25],[26,574]]. AutoScientist not run (Adaption import pending, see log).
8. GitHub: https://github.com/pintu544/truthlens-buildfest
9. Live demo: https://truthlens-buildfest.vercel.app (screenshots + walkthrough script in repo docs/)
10. Model weights: public/model.json in repo (vocab, IDF, coefficients, intercept) — browser inference, fully verifiable.
