"""
Prediction helper. It has no Django code in it, so you can test it on its own.
"""
from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent / "model" / "glass_model.joblib"

FEATURES = ["RI", "Na", "Mg", "Al", "Si", "K", "Ca", "Ba", "Fe"]

GLASS_TYPES = {
    1: "Building windows (float processed)",
    2: "Building windows (non-float processed)",
    3: "Vehicle windows (float processed)",
    5: "Containers",
    6: "Tableware",
    7: "Headlamps",
}

_model = None  # loaded once, then reused


def load_model(path=MODEL_PATH):
    global _model
    if _model is None:
        _model = joblib.load(path)
    return _model


def predict_glass(values):
    """values: dict like {"RI": 1.52, "Na": 13.6, ...}
    Returns (best_label, [(label, probability), ...] sorted high to low)."""
    model = load_model()
    row = pd.DataFrame([[float(values[f]) for f in FEATURES]], columns=FEATURES)
    probabilities = model.predict_proba(row)[0]

    ranked = sorted(
        ((GLASS_TYPES[int(c)], float(p)) for c, p in zip(model.classes_, probabilities)),
        key=lambda item: item[1],
        reverse=True,
    )
    return ranked[0][0], ranked
