# Ask the user for a filename
filename = input("Enter a filename to open: ")

try:
    # Try to open and read the file
    with open(filename, "r") as file:
        content = file.read()
        print("File contents:")
        print(content)

except FileNotFoundError:
    # Friendly error message instead of a crash
    print("Oops! That file doesn't exist yet.")
