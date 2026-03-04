# -*- # ===============================
# Z-Score & Outlier Detection
# ===============================

import numpy as np
import pandas as pd

# Sample dataset (Normal distribution example)
np.random.seed(42)
data = np.random.normal(loc=1000, scale=200, size=1000)

df = pd.DataFrame(data, columns=["score"])

# 1️⃣ Calculate Mean (μ) and Standard Deviation (σ)
mu = df["score"].mean()
sigma = df["score"].std()

# 2️⃣ Compute Z-Score
df["z_score"] = (df["score"] - mu) / sigma

# 3️⃣ Identify Outliers (|Z| > 3)
outliers = df[abs(df["z_score"]) > 3]

# Output Results
print("Mean (μ):", round(mu, 2))
print("Standard Deviation (σ):", round(sigma, 2))
print("Number of Outliers:", len(outliers))
print("\nOutliers:")
print(outliers)


