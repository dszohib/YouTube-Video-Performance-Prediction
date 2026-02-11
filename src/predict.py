import joblib
import pandas as pd

def predict_views(input_data: dict):
    model = joblib.load("models/youtube_views_model.pkl")
    feature_columns = joblib.load("models/feature_columns.pkl")

    df = pd.DataFrame([input_data])

    df = pd.get_dummies(df)

    for col in feature_columns:
        if col not in df.columns:
            df[col] = 0

    df = df[feature_columns]

    prediction = model.predict(df)[0]
    return int(prediction)

if __name__ == "__main__":
    sample_input = {
        "title_length": 40,
        "tags_count": 15,
        "duration_minutes": 10,
        "subscribers": 50000,
        "like_ratio": 0.9,
        "comments": 100,
        "upload_day": "Saturday",
        "category": "Tech"
    }

    print("Predicted Views:", predict_views(sample_input))
