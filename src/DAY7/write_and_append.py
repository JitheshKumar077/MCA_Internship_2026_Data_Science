# Ask the user for input
name = input("Enter your name: ")
daily_goal = input("Enter your daily goal: ")

# Append to the journal file
with open("journal.txt", "a") as file:
    file.write(f"Name: {name}, Goal: {daily_goal}\n")

print("Journal entry saved.")
