import pandas as pd
import os
from sklearn.model_selection import train_test_split

def preprocess():
    os.makedirs("data/processed", exist_ok=True)

    df = pd.read_csv("data/raw/youtube_video_data.csv")

    df = pd.get_dummies(df, columns=["upload_day", "category"], drop_first=True)

    X = df.drop("views", axis=1)
    y = df["views"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    X_train.to_csv("data/processed/X_train.csv", index=False)
    X_test.to_csv("data/processed/X_test.csv", index=False)
    y_train.to_csv("data/processed/y_train.csv", index=False)
    y_test.to_csv("data/processed/y_test.csv", index=False)

    print("✅ Data Preprocessing Done!")
    print("Train shape:", X_train.shape)
    print("Test shape:", X_test.shape)

if __name__ == "__main__":
    preprocess()
