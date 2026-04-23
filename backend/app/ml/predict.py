import joblib
import pandas as pd

model = joblib.load("app/ml/irrigation_model.pkl")


def predict_irrigation(data: dict):
    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    return bool(prediction)