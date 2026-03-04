import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Create Dataset
# -----------------------------
data = {
    "Age": [25,30,35,40,28,32,45,50,23,36,29,41],
    "Salary": [30000,40000,50000,65000,42000,48000,80000,90000,28000,52000,46000,70000],
    "Experience": [1,3,7,10,2,5,15,20,1,8,4,12],
    "Department": ["IT","HR","IT","Finance","HR","IT","Finance","Finance","HR","IT","HR","Finance"],
    "Gender": ["M","F","M","M","F","F","M","M","F","F","M","F"]
}

df = pd.DataFrame(data)

# -----------------------------
# 1️⃣ Numerical Column Analysis (Salary)
# -----------------------------
plt.figure()
sns.histplot(df["Salary"], kde=True)
plt.title("Histogram with KDE - Salary")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()

# Skewness & Kurtosis
print("Salary Skewness:", df["Salary"].skew())
print("Salary Kurtosis:", df["Salary"].kurt())

# -----------------------------
# 2️⃣ Categorical Column Analysis (Department)
# -----------------------------
plt.figure()
sns.countplot(x="Department", data=df)
plt.title("Count Plot - Department")
plt.show()

print("\nDepartment Counts:")
print(df["Department"].value_counts())

# -----------------------------
# 3️⃣ Categorical Column (Gender)
# -----------------------------
plt.figure()
sns.countplot(x="Gender", data=df)
plt.title("Count Plot - Gender")
plt.show()

print("\nGender Counts:")
print(df["Gender"].value_counts())
