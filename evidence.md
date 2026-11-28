# Evidence

## Validation

- Training rows: 10,822
- Hidden-style test rows: 2,178 generated predictions
- Method: hybrid word and character TF-IDF features with a linear SVM classifier
- Labels: old and new team names normalized to seven current teams (`Installations`, `Repairs`, `Consumables`, `Billing`, `Returns & Replacement`, `Warranty Claims`, `Product Advice`)
- 5-fold stratified cross-validation accuracy: **95.69%** mean; fold scores 96.44%, 95.75%, 95.66%, 95.75%, 94.87%
- Temporal holdout (requests from 1 April 2026 onward): **95.60%**, n=2,135

## Error analysis

The estimated recent-period error rate is **4.40%** (94 of 2,135).

The model gets mixed-intent and ambiguous requests wrong most often. Typical examples combine a real fault with a warranty/consumables phrase, combine an invoice and installation request, or contain a non-payment mention of “paid” or “wrong model.” It can also confuse vague repair language (`not happy`, `issue with machine`) with consumables. Consumables is the weakest class in the reported holdout (0.913 F1); other classes are 0.953–0.976 F1.

## Reproducibility

Place the supplied `train.csv` beside the scripts and run:

```powershell
python -m pip install -r requirements.txt
python train_model.py
python evaluate.py
python generate_predictions.py
python app.py
```

`evaluate.py` reports five-fold and temporal results. `predictions.csv` contains one row per test request ID and exactly the required `request_id,team` shape.
