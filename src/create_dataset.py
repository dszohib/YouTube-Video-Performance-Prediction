import pandas as pd
import numpy as np
import os
import random

def create_dataset():
    os.makedirs("data/raw", exist_ok=True)

    categories = ["Education", "Entertainment", "Gaming", "Tech", "Finance", "Lifestyle", "Music"]
    upload_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    data = []

    for _ in range(2000):
        title_length = random.randint(10, 100)
        tags_count = random.randint(1, 30)
        duration_minutes = random.randint(1, 60)
        upload_day = random.choice(upload_days)
        category = random.choice(categories)
        subscribers = random.randint(100, 500000)
        like_ratio = round(random.uniform(0.4, 0.99), 2)
        comments = random.randint(0, 10000)

        base_views = subscribers * random.uniform(0.2, 3.0)
        views = base_views + (tags_count * 200) + (duration_minutes * 100) + (comments * 2)

        if category == "Music":
            views *= 1.4
        elif category == "Tech":
            views *= 1.2
        elif category == "Finance":
            views *= 1.1

        if upload_day in ["Saturday", "Sunday"]:
            views *= 1.3

        views = views * like_ratio
        views = int(max(views, 100))

        data.append({
            "title_length": title_length,
            "tags_count": tags_count,
            "duration_minutes": duration_minutes,
            "upload_day": upload_day,
            "category": category,
            "subscribers": subscribers,
            "like_ratio": like_ratio,
            "comments": comments,
            "views": views
        })

    df = pd.DataFrame(data)
    df.to_csv("data/raw/youtube_video_data.csv", index=False)

    print("✅ Dataset created successfully: data/raw/youtube_video_data.csv")
    print(df.head())

if __name__ == "__main__":
    create_dataset()
