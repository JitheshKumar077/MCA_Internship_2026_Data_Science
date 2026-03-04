import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Sample dataset
data = {
    "Transmission": ["Automatic", "Manual", "Automatic", "Manual", "Automatic"],
    "Color": ["Red", "Blue", "Green", "Red", "Blue"]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)
