# Ask for user's name
name = input("Enter your name: ")

# Ask for current age
age = input("Enter your current age: ")

# Convert age to integer
age = int(age)

# Calculate age in 2030 (current year assumed 2026 → +4 years)
new_age = age + 4

# Print result
print(f"Hey {name}, you will be {new_age} years old in 2030!")
