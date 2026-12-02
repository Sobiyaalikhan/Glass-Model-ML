# Glass Type Predictor (Django + Machine Learning)

A beginner project: type in the chemical composition of a glass sample
(refractive index + 8 elements) and a Random Forest model predicts the glass type
(window, container, tableware, headlamp...).

Dataset: UCI "Glass Identification" (214 samples, 6 classes).

## Project layout

```
glass_project/
├── manage.py              # Django's command-line tool
├── train_model.py         # STEP 1: trains the ML model and saves it
├── requirements.txt
├── model/                 # created by train_model.py (glass_model.joblib)
├── glassproject/          # Django settings + main urls
└── predictor/             # our app
    ├── ml.py              # loads the model and makes predictions
    ├── forms.py           # the 9 input fields
    ├── views.py           # connects form -> model -> page
    ├── urls.py
    └── templates/predictor/index.html
```

## How to run

```bash
pip install -r requirements.txt

python train_model.py        # downloads the data, trains, saves model/glass_model.joblib
python manage.py runserver   # then open http://127.0.0.1:8000
```

Click **Fill example**, then **Predict**.

## How it works

1. `train_model.py` reads the data, splits it 80/20 into train/test, trains a
   `RandomForestClassifier`, prints test accuracy and saves the model with `joblib`.
2. When you submit the form, `views.py` validates the 9 numbers (`forms.py`)
   and passes them to `predictor/ml.py`.
3. `ml.py` loads the saved model once and returns the predicted type with the
   probability for every class, which the template draws as bars.

## Ideas to extend it

- Try other models (`DecisionTreeClassifier`, `KNeighborsClassifier`) and compare accuracy.
- Show a confusion matrix or feature importances page.
- Save each prediction to a database table (add a Django model).
- Note: the dataset is small and imbalanced, so rare classes are predicted less reliably.
"# Glass-Model-ML" 
