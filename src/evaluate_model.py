import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def evaluate():
    os.makedirs("reports", exist_ok=True)

    X_test = pd.read_csv("data/processed/X_test.csv")
    y_test = pd.read_csv("data/processed/y_test.csv").values.ravel()

    model = joblib.load("models/youtube_views_model.pkl")

    preds = model.predict(X_test)

    mae = mean_absolute_error(y_test, preds)
    rmse = mean_squared_error(y_test, preds) ** 0.5
    r2 = r2_score(y_test, preds)

    print("📌 Model Evaluation Results")
    print(f"MAE: {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R2 Score: {r2:.4f}")

    plt.figure(figsize=(8, 5))
    plt.scatter(y_test, preds, alpha=0.5)
    plt.xlabel("Actual Views")
    plt.ylabel("Predicted Views")
    plt.title("Actual vs Predicted Views")
    plt.savefig("reports/actual_vs_predicted.png")
    plt.close()

    print("✅ Evaluation plot saved in reports/actual_vs_predicted.png")

if __name__ == "__main__":
    evaluate()
