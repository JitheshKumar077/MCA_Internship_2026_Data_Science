# Ask for total bill amount (float for decimals)
total_bill = float(input("Enter the total bill amount: "))

# Ask for number of people
num_people = int(input("Enter the number of people: "))

# Calculate share per person
share = total_bill / num_people

# Print result
print(f"Total Bill: {total_bill}. Each person pays: {share}")

# Bonus: Check data types
print("Type of total_bill:", type(total_bill))
print("Type of num_people:", type(num_people))
print("Type of share:", type(share))
