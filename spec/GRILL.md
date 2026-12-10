# GRILL — TruthLens (Track 01)
1. Completion evidence? Live URL: paste text → verdict, confidence, signals; held-out metrics in README.
2. Stack? Next.js static app on Vercel; model inference in browser from exported TF-IDF+logistic weights (no server cost, fast).
3. Dataset? HC3 (human vs ChatGPT answers) via Hugging Face datasets-server; documented source, balanced, held-out split seed 42.
4. Adaption? Attempt Adaptive Data via official SDK with Doppler key; log job ids/metrics or exact blocker. Local model is fallback, never claimed as Adaption-trained.
5. Honesty? Label probabilities as model estimates, not proof; short text warning; metrics only from held-out split.
6. Signals? Sentence-length burstiness, lexical diversity, punctuation, common AI-phrase hits — computed features, honestly named.
7. Failure modes? Empty/short text → ask for more; model file missing → error state.
8. Deferred? Image/audio/video detection, accounts, history.
9. Deploy? Personal Vercel (8709793486jio-5691), public GitHub pintu544.
10. Submission? Prepare all 10 Unstop fields in file; do not submit final form.
