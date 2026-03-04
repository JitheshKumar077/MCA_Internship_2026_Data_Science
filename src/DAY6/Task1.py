def calc_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter   # return as a tuple

# Get user input
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

# Call the function
area, perimeter = calc_rectangle(length, width)

# Output the results
print(f"Area: {area}, Perimeter: {perimeter}")
