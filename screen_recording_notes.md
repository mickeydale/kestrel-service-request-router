# Three-minute screen recording outline

1. 0:00–0:35 — Open the data pack and explain the 10,822 historical labels and 2,178 test requests.
2. 0:35–1:10 — Run `python train_model.py`, `python evaluate.py`, and show the 95.69% 5-fold and 95.60% temporal scores.
3. 1:10–1:45 — Run `python app.py`, open the browser screen, submit a leaking-purifier request, and show the Repairs result and employee-readable reason.
4. 1:45–2:20 — Show `predictions.csv`, explain that old/new team names were normalized and raw files are excluded for policy compliance.
5. 2:20–2:50 — Explain that an initial policy-rule-only approach was thrown away, then a model/rule override was rejected because the text model validated better.
6. 2:50–3:00 — State the launch recommendation: shadow pilot for one week, then controlled rollout; bot remains live until stable.
