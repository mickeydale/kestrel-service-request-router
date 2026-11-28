# Kestrel Service-Request Router

A local, key-free router for one service-request record. It uses a trained word/character TF-IDF + LinearSVC model, with policy-based reasons. If `model.joblib` is absent, it starts using a policy-keyword fallback instead of failing.

## Clean-machine start

Requires Python 3.10+.

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:8000. No API key or external model is required.

The repository intentionally does not contain the supplied customer/service-request CSVs or trained model. This follows the pack's policy against publishing operational data.

With the supplied local `train.csv` present:

```powershell
python train_model.py
python app.py
```

The service then loads `model.joblib` automatically. Generate the required submission file:

```powershell
python generate_predictions.py
```

## API

`POST /route`

```json
{"request_text":"water purifier is leaking from the bottom","product_family":"Water Purifier","warranty_status":"in_warranty"}
```

Response:

```json
{"team":"Repairs","reasons":["The message reports a fault..."],"method":"trained text model"}
```

The service also exposes `GET /health` and `GET /`.

## Files

- `app.py` / `index.html`: local service and screen
- `predictor.py`: fallback and explainable routing
- `train_model.py`: reproducible training
- `evaluate.py`: 5-fold and recent-period evaluation
- `generate_predictions.py`: creates `predictions.csv`
- `predictions.csv`: 2,178 required submission rows
