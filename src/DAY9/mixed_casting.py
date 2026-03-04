import pandas as pd

# Create the Series
usernames = pd.Series([' Alice ', 'bOB', ' Charlie_Data ', 'daisy'])

# Clean the usernames
cleaned_usernames = usernames.str.strip().str.lower()

# Check for letter 'a'
contains_a = cleaned_usernames.str.contains('a')

# Output
print("Cleaned Usernames:")
print(cleaned_usernames)

print("\nContains letter 'a':")
print(contains_a)
