import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, MinMaxScaler

# Example dataset
data = {
    "Age": [25,30,35,40,28,32,45,50,23,36,29,41],
    "Salary": [30000,40000,50000,65000,42000,48000,80000,90000,28000,52000,46000,70000]
}

df = pd.DataFrame(data)

# -----------------------------
# Standardization (Mean=0, Std=1)
# -----------------------------
scaler_standard = StandardScaler()
df_standardized = pd.DataFrame(
    scaler_standard.fit_transform(df),
    columns=df.columns
)

# -----------------------------
# Normalization (0 to 1)
# -----------------------------
scaler_minmax = MinMaxScaler()
df_normalized = pd.DataFrame(
    scaler_minmax.fit_transform(df),
    columns=df.columns
)

# -----------------------------
# Histogram Before Scaling
# -----------------------------
plt.figure()
plt.hist(df["Salary"], bins=10)
plt.title("Salary Before Scaling")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()

# -----------------------------
# Histogram After Standardization
# -----------------------------
plt.figure()
plt.hist(df_standardized["Salary"], bins=10)
plt.title("Salary After Standardization")
plt.xlabel("Standardized Salary")
plt.ylabel("Frequency")
plt.show()

# -----------------------------
# Histogram After Normalization
# -----------------------------
plt.figure()
plt.hist(df_normalized["Salary"], bins=10)
plt.title("Salary After Normalization (0-1)")
plt.xlabel("Normalized Salary")
plt.ylabel("Frequency")
plt.show()
