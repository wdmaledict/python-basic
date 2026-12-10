# Task 1: Ask the user for their age. If they type something that is not
# a whole number, print "Age must be a whole number".
#
# Example input: 30     Expected output: You are 30 years old.
# Example input: thirty Expected output: Age must be a whole number

try:
    age = int(input("How old are you: "))
    print(f"Your are {age} years old")
except ValueError:
    print("Age must be a whole number")


# Task 2: Ask the user for two whole numbers and print the result of
# dividing the first by the second. Handle BOTH possible problems
# with two separate except blocks:
#   - input is not a whole number → "Please enter whole numbers"
#   - second number is 0          → "Cannot divide by zero"
#
# Example input: 10 and 4   Expected output: 2.5
# Example input: 10 and 0   Expected output: Cannot divide by zero
# Example input: ten and 2  Expected output: Please enter whole numbers

try:
    number1 = int(input("Enter first whole number: "))
    number2 = int(input("Enter second whole number: "))
    result = number1 / number2
    print(result)
except ValueError:
    print("Please enter whole numbers")
except ZeroDivisionError:
    print("Cannot divide by zero")
              

# Task 3: Use this dictionary:
# stock = {"apple": 5, "banana": 0, "cherry": 12}
# Ask the user for a fruit and print how many are in stock.
# If the fruit is not in the dictionary, print "No such fruit".
# Use try/except, not an if with "in".
#
# Example input: cherry   Expected output: cherry: 12
# Example input: mango    Expected output: No such fruit

stock = {
    "apple": 5,
    "banana": 0,
    "cherry": 12
}

fruit = input("Enter the name of a fruit: ")
try:
    print(f"{fruit}: {stock[fruit]}")
except KeyError:
    print("No such fruit")    

# Task 4: Use this list:
# colors = ["red", "green", "blue"]
# Ask the user for a position (1, 2 or 3) and print the color at that position.
# Handle both: input that is not a number, and a number with no color at that position.
#
# Example input: 2      Expected output: green
# Example input: 7      Expected output: No color at that position
# Example input: two    Expected output: Please enter a number

colors = [
    "red",
    "green",
    "blue"
]

try:
    position = int(input("Enter a position (1, 2 or 3): "))
    if position < 1:
        print("No color at that position")
    else:
        print(colors[position - 1])
except ValueError:
    print("Please enter a number")
except IndexError:
    print("No color at that position")        


# Task 5: The code  below hides a bug. Run it with input 5.
# Find the bug, fix it, and write a comment explaining
# why "except:" without a name made the bug hard to find.

try:
    n = int(input("Number: "))
    print(f"Double: {n * 2}")
    print(f"Triple: {n * 3}")
except ValueError:
    print("Invalid input")

# A bare "except:" catches all exceptions (such as NameError or TypeError),
# not just ValueError from int(). That hides real bugs in the code and makes
# unrelated errors look like invalid user input.    




