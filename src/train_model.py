import pandas as pd
import os
import joblib
from sklearn.ensemble import RandomForestRegressor

def train_model():
    os.makedirs("models", exist_ok=True)

    X_train = pd.read_csv("data/processed/X_train.csv")
    y_train = pd.read_csv("data/processed/y_train.csv").values.ravel()

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(X_train, y_train)

    joblib.dump(model, "models/youtube_views_model.pkl")
    joblib.dump(list(X_train.columns), "models/feature_columns.pkl")

    print("✅ Model trained and saved successfully!")

if __name__ == "__main__":
    train_model()
