# Task 1: Write a function get_float(prompt) that keeps asking until the user
# enters a number (decimals allowed), then returns it.
# On invalid input print "Please enter a number".
# Use it to ask for a price and print it with 2 decimals.
#
# Example inputs: abc, 9.99
# Expected output:
# Please enter a number
# Price: 9.99

def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number")

price = get_float("Enter price: ")
print(f"Price: {price:.2f}")         


# Task 2: Write a function get_positive_int(prompt) that keeps asking until
# the user enters a whole number greater than 0, then returns it.
#   - not a whole number → "Please enter a whole number"
#   - 0 or negative      → "Number must be greater than 0"
#
# Example inputs: two, -3, 0, 4
# Expected output:
# Please enter a whole number
# Number must be greater than 0
# Number must be greater than 0
# You chose 4

def get_positive_int(prompt):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please enter a whole number")
            continue

        if number <= 0:
            print("Number must be greater than 0")
            continue

        return number


number = get_positive_int("Enter positive number: ")
print(f"You chose {number}")


# Task 3: Write a function get_int_in_range(prompt, low, high) that keeps asking
# until the user enters a whole number between low and high (including both).
# Use it to ask for a rating from 1 to 5.
#
# Example inputs: x, 9, 3
# Expected output:
# Please enter a whole number
# Number must be between 1 and 5
# Rating: 3

def get_int_in_range(prompt, low, high):
    while True:
        try:
            num = int(input(prompt))
        except ValueError:
            print("Please enter a whole number") 
            continue   

        if num < low or num > high:
            print(f"Number must be between {low} and {high}")
            continue

        return num


rating = get_int_in_range("Enter rating (1-5): ", 1, 5)
print(f"Rating: {rating}")


# Task 4: Using get_int_in_range from Task 3, ask the user for three scores
# from 0 to 100 and print their average with 1 decimal.
# Do not write any new try/except for this task.
#
# Example inputs: 80, abc, 90, 150, 100
# Expected output:
# Please enter a whole number
# Number must be between 0 and 100
# Average: 90.0

count = 3
total = 0

for i in range(1, count + 1):
    score = get_int_in_range(f"Enter score {i} (0-100): ", 0, 100)
    total += score

average = total / count
print(f"Average: {average:.1f}")    


# Task 5: The function below never returns, even for valid input like 7.
# Find the bug, fix it, and write a comment explaining it.

def get_number(prompt):
    while True:
        try:
            n = int(input(prompt))
            return n # The function was missing a return statement, so it never exited the loop or returned n even on valid input.
        except ValueError:
            print("Please enter a whole number")





