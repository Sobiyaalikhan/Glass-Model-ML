"""
Step 1: train the machine-learning model.

Run:  python train_model.py
It downloads the classic UCI "Glass Identification" dataset (214 samples),
trains a Random Forest, prints the accuracy and saves the model to
model/glass_model.joblib.  The Django app loads that file later.
"""
import argparse
import urllib.request
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

BASE_DIR = Path(__file__).resolve().parent
DATA_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/glass/glass.data"
COLUMNS = ["Id", "RI", "Na", "Mg", "Al", "Si", "K", "Ca", "Ba", "Fe", "Type"]
FEATURES = ["RI", "Na", "Mg", "Al", "Si", "K", "Ca", "Ba", "Fe"]


def load_data(path):
    """Read the dataset. Downloads it the first time if it is missing."""
    path = Path(path)
    if not path.exists():
        print(f"Downloading dataset to {path} ...")
        urllib.request.urlretrieve(DATA_URL, path)
    return pd.read_csv(path, header=None, names=COLUMNS)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default=str(BASE_DIR / "glass.data"))
    parser.add_argument("--out", default=str(BASE_DIR / "model" / "glass_model.joblib"))
    args = parser.parse_args()

    df = load_data(args.data)
    X = df[FEATURES]   # chemical composition (inputs)
    y = df["Type"]     # glass type (what we predict)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    accuracy = accuracy_score(y_test, model.predict(X_test))
    print(f"Test accuracy: {accuracy:.2%}")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, out)
    print(f"Model saved to {out}")


if __name__ == "__main__":
    main()
