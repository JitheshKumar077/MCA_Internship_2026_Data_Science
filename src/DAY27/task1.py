# Import required libraries
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import math

# Load the dataset
df = pd.read_csv(r"D:\DS_AI_INTERNSHIP\src\DAY27\hiring.csv")

# Display dataset
print("Dataset:\n", df)

# Convert experience words to numbers
df['experience'] = df['experience'].replace({
    'zero':0,
    'one':1,
    'two':2,
    'three':3,
    'four':4,
    'five':5,
    'six':6,
    'seven':7,
    'eight':8,
    'nine':9,
    'ten':10,
    'eleven':11
})

df['experience'] = df['experience'].fillna(0)

# Fill missing test score
import math
median_test_score = math.floor(df['test_score(out of 10)'].mean())
df['test_score(out of 10)'] = df['test_score(out of 10)'].fillna(median_test_score)
# Define input features (X) and output (y)
X = df[['experience','test_score(out of 10)','interview_score(out of 10)']]
y = df['salary($)']

# Create and train the model
model = LinearRegression()
model.fit(X, y)

# Predict salary for candidates
salary1 = model.predict([[2,9,6]])
salary2 = model.predict([[12,10,10]])

# Print predictions
print("\nPredicted Salary for (2 yr exp, 9 test, 6 interview):", salary1)
print("Predicted Salary for (12 yr exp, 10 test, 10 interview):", salary2)

# Print model coefficients
print("\nModel Coefficients:", model.coef_)
print("Model Intercept:", model.intercept_)