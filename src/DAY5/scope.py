x = 10  # Global variable

def show_value():
    x = 5   # Local variable (different from global x)
    print(x)

show_value()
print(x)
