import pandas as pd
import numpy as np
import datetime

np.random.seed(42)
dates = pd.date_range(start="2026-04-01", end="2026-05-15")
n = len(dates)

data = {
    "date": dates,
    "followers": np.cumsum(np.random.randint(-5, 20, size=n)) + 1000,
    "likes": np.random.randint(50, 500, size=n),
    "comments": np.random.randint(5, 50, size=n),
    "shares": np.random.randint(1, 30, size=n),
    "saves": np.random.randint(1, 20, size=n),
    "impressions": np.random.randint(1000, 5000, size=n),
    "reach": np.random.randint(800, 4000, size=n),
    "hashtag": np.random.choice(["#python", "#streamlit", "#data", "#analytics", "#coding"], size=n)
}

df = pd.DataFrame(data)
df.to_csv("sample_data.csv", index=False)
print("sample_data.csv generated successfully.")
