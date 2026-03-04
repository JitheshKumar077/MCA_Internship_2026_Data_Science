import pandas as pd

# Create the Series
products = pd.Series(
    [700, 150, 300],
    index=["Laptop", "Mouse", "Keyboard"]
)

# Access Laptop price using label-based indexing
laptop_price = products["Laptop"]

# Slice first two products using positional indexing
first_two_products = products.iloc[0:2]

# Output
print("Full Series:")
print(products)

print("\nPrice of Laptop:")
print(laptop_price)

print("\nFirst two products:")
print(first_two_products)
