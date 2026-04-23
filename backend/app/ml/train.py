import joblib
from sklearn.ensemble import RandomForestClassifier
from app.ml.dataset import load_dataset


def train_model():
    data = load_dataset()

    X = data[["soil_moisture", "temperature", "soil_ph"]]
    y = data["irrigate"]

    model = RandomForestClassifier(n_estimators=100)
    model.fit(X, y)

    joblib.dump(model, "app/ml/irrigation_model.pkl")

    print("Modelo treinado com sucesso!")


if __name__ == "__main__":
    train_model()