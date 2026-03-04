# ==========================================
# Mini Project 1 - Exploratory Data Analysis
# ==========================================

# PHASE 1: SETUP & INSPECTION
# ------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set(style="whitegrid")

# Load dataset
df = pd.read_csv(r"D:\DS_AI_INTERNSHIP\src\DAY20\customer_analytics.csv")

print("===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== DATASET INFO =====")
print(df.info())

print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

print("\n===== DATA SHAPE =====")
print(df.shape)


# PHASE 2: DATA CLEANING
# ------------------------------------------

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Handle missing values
# Example strategy:

# Fill numeric columns with median
numeric_cols = df.select_dtypes(include=np.number).columns
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Fill categorical columns with mode
categorical_cols = df.select_dtypes(include="object").columns
for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicates
print("\nDuplicates before removal:", df.duplicated().sum())
df = df.drop_duplicates()
print("Duplicates after removal:", df.duplicated().sum())

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# PHASE 3: UNIVARIATE ANALYSIS
# ------------------------------------------

# 1. Histogram for Age (if exists)
if 'Age' in df.columns:
    plt.figure(figsize=(6,4))
    sns.histplot(df['Age'], bins=20)
    plt.title("Distribution of Age")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()

# 2. Histogram for Spending Score (if exists)
if 'Spending Score' in df.columns:
    plt.figure(figsize=(6,4))
    sns.histplot(df['Spending Score'], bins=20)
    plt.title("Distribution of Spending Score")
    plt.xlabel("Spending Score")
    plt.ylabel("Count")
    plt.show()

# 3. Bar Chart for categorical variable
if len(categorical_cols) > 0:
    col = categorical_cols[0]
    plt.figure(figsize=(6,4))
    sns.countplot(x=col, data=df)
    plt.title(f"Distribution of {col}")
    plt.xticks(rotation=45)
    plt.show()


# PHASE 3: BIVARIATE ANALYSIS
# ------------------------------------------

# Scatter plot between first two numeric columns
if len(numeric_cols) >= 2:
    plt.figure(figsize=(6,4))
    sns.scatterplot(x=df[numeric_cols[0]],
                    y=df[numeric_cols[1]])
    plt.title(f"{numeric_cols[0]} vs {numeric_cols[1]}")
    plt.xlabel(numeric_cols[0])
    plt.ylabel(numeric_cols[1])
    plt.show()

# Boxplot of numeric vs categorical (if possible)
if len(categorical_cols) > 0 and len(numeric_cols) > 0:
    plt.figure(figsize=(6,4))
    sns.boxplot(x=df[categorical_cols[0]],
                y=df[numeric_cols[0]])
    plt.title(f"{numeric_cols[0]} by {categorical_cols[0]}")
    plt.xticks(rotation=45)
    plt.show()


# PHASE 4: CORRELATION MATRIX
# ------------------------------------------

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap='coolwarm')
plt.title("Correlation Matrix")
plt.show()


# EXECUTIVE SUMMARY PRINT (Console Output)
# ------------------------------------------

print("\n===== EXECUTIVE SUMMARY =====")
print("1. The dataset shows the distribution patterns of numerical features.")
print("2. Correlation heatmap highlights relationships between variables.")
print("3. Missing values and duplicates were handled appropriately.")