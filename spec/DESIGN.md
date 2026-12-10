# DESIGN
Architecture: Python training (HC3 download -> clean/balance/split -> TF-IDF word+char ngrams + LogisticRegression -> export weights JSON) -> Next.js app imports weights, tokenizes in browser, sigmoid probability + feature signals. Adaption attempt in parallel via SDK, logged.
Data: data/dataset.csv (text,label,source), model/metrics.json, public/model.json (vocab, idf, coef, intercept).
API: none server-side; client function analyze(text) -> {pAI, verdict, signals[]}.
Decisions: browser inference (free, private, fast) over hosted Python; TF-IDF logistic (interpretable, exportable) over transformer (heavy, opaque).
UI (Impeccable, Operate mode): forensic-lab desk — ink navy, paper, amber signal accents, mono data labels, verdict gauge, signal bars. Audience: evaluators; scanable, no marketing fluff.
Risks: HC3 domain shift (mitigate: honest caveat, signals), Adaption API block (log + local fallback), short text (warning).
