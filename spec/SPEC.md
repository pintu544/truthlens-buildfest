# SPEC — TruthLens
Problem: Teachers, editors, recruiters cannot quickly triage whether submitted text is human-written or AI-generated; existing detectors are opaque.
Users: evaluators triaging text; hackathon judges verifying a trained model.
FR1 System SHALL accept pasted text (>=40 words recommended) and return human vs AI verdict.
FR2 System SHALL show calibrated-looking probability/confidence and label it an estimate.
FR3 System SHALL show supporting signals: burstiness, lexical diversity, avg sentence length, AI-phrase hits.
FR4 System SHALL train on labelled human/AI dataset with held-out split and report accuracy/F1/confusion.
FR5 System SHALL attempt Adaption dataset adaptation/training and log evidence or exact blocker.
FR6 System SHALL be live on Vercel with public repo, README, demo assets, submission text.
NFR: inference <1s client-side; no text leaves browser; mobile responsive.
Judging map: Impact=FR1, Innovation=FR3 transparency, Functionality=FR1/2/6, Adaption=FR5, Presentation=FR6.
Out of scope: image/audio/video, accounts, plagiarism, proof of authorship.
