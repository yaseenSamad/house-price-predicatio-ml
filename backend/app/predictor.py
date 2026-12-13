"""Loads the saved Phase 7 pipeline once and turns validated input into a price."""

import json
import os
import sys
from pathlib import Path

import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# The saved pipeline calls src.features.add_ratio_features, so `src` must be importable.
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

MODEL_DIR = Path(os.environ.get("MODEL_DIR", PROJECT_ROOT / "models"))
PRICE_CAP = 500_001          # training prices stop here (Phase 2)
HIGH_INCOME = 10.0           # $100k+: only ~1.5% of rows, and 84% of those have capped prices


class HousePricePredictor:
    def __init__(self, model_dir: Path = MODEL_DIR):
        self.pipeline = joblib.load(model_dir / "house_price_model.joblib")
        self.info = json.loads((model_dir / "model_info.json").read_text())
        self.input_columns = self.info["input_columns"]

    def predict(self, neighbourhood: dict) -> dict:
        row = pd.DataFrame([neighbourhood], columns=self.input_columns)   # same column order as training
        price = float(self.pipeline.predict(row)[0])

        warning = None
        if price >= 400_000 or neighbourhood["median_income"] >= HIGH_INCOME:
            # Few, mostly capped training examples here; the degree-2 curve even bends DOWN above
            # income ~12 (found by the API tests, Lesson 8.2). Be honest with the user.
            warning = self.info["note"]
        elif price < 15_000:   # the training data's lowest price is ~$15k
            warning = "Unusual input: the prediction is below any price seen in training and is unreliable."

        return {
            "predicted_price": round(max(price, 0.0), 2),   # a price can't be negative
            "typical_error": self.info["test_rmse"],
            "warning": warning,
        }
