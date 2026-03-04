# ==============================
# Identify Normal vs Skewed Data
# ==============================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde, skew

np.random.seed(42)

# 1️⃣ Normal Distribution (Human Heights)
heights = np.random.normal(loc=170, scale=10, size=1000)

# 2️⃣ Right-Skewed Distribution (Household Incomes)
incomes = np.random.exponential(scale=50000, size=1000)

# 3️⃣ Left-Skewed Distribution (Easy Exam Scores)
scores = 100 - np.random.exponential(scale=10, size=1000)

datasets = {
    "Normal Distribution (Heights)": heights,
    "Right-Skewed Distribution (Incomes)": incomes,
    "Left-Skewed Distribution (Exam Scores)": scores
}

for title, data in datasets.items():
    
    df = pd.DataFrame(data, columns=["Value"])
    
    mean_val = df["Value"].mean()
    median_val = df["Value"].median()
    skewness_val = skew(df["Value"])
    
    print("\n==============================")
    print(title)
    print("==============================")
    print(f"Mean: {mean_val:.2f}")
    print(f"Median: {median_val:.2f}")
    print(f"Skewness: {skewness_val:.2f}")
    
    # Plot Histogram
    plt.figure()
    plt.hist(df["Value"], bins=30, density=True)
    
    # KDE Overlay
    kde = gaussian_kde(df["Value"])
    x_vals = np.linspace(df["Value"].min(), df["Value"].max(), 500)
    plt.plot(x_vals, kde(x_vals))
    
    plt.title(title)
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.show()
