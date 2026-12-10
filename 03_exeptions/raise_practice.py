# Task 1: Write a function apply_discount(price, percent) that returns the price
# after the discount. Raise ValueError with a clear message if:
#   - price is negative          → "Price cannot be negative"
#   - percent is not 0 to 100    → "Percent must be between 0 and 100"
# Call it three times with try/except/else and print the result or the error.
#
# Calls: apply_discount(100, 20), apply_discount(-5, 10), apply_discount(50, 150)
# Expected output:
# New price: 80.00
# Error: Price cannot be negative
# Error: Percent must be between 0 and 100

# def apply_discount(price, percent):
#     if price < 0:
#         raise ValueError("Price cannot be negative")
#     if percent < 0 or percent > 100:
#         raise ValueError("Percent must be between 0 and 100")

#     return price * (1 - percent / 100)


# calls = [
#     (100, 20),
#     (-5, 10),
#     (50, 150),
# ]

# for price, percent in calls:
#     try:
#         new_price = apply_discount(price, percent)
#     except ValueError as error:
#         print(f"Error: {error}")
#     else:
#         print(f"New price: {new_price:.2f}")


# Task 2: Write a function withdraw(balance, amount) that returns the new balance.
# Raise ValueError if:
#   - amount is 0 or negative     → "Amount must be greater than 0"
#   - amount is bigger than balance → "Not enough money"
#
# Calls: withdraw(100, 30), withdraw(100, 0), withdraw(100, 250)
# Expected output:
# New balance: 70
# Error: Amount must be greater than 0
# Error: Not enough money

# def withdraw(balance, amount):
#     if amount <= 0:
#         raise ValueError("Amount must be greater than 0")
#     if amount > balance:
#         raise ValueError("Not enough money")

#     return balance - amount


# calls = [
#     (100, 30),
#     (100, 0),
#     (100, 250),
# ]

# for balance, amount in calls:
#     try:
#         new_balance = withdraw(balance, amount)
#     except ValueError as error:
#         print(f"Error: {error}")
#     else:
#         print(f"New balance: {new_balance}")


# Task 3: Use this list:
# products = [
#     {"name": "pen", "price": 1.5},
#     {"name": "tape", "price": 2.0},
#     {"name": "stapler", "price": 7.25},
# ]
# Write a function find_product(products, name) that returns the product dictionary.
# If no product has that name, raise ValueError("Product not found").
# Ask the user for a product name and print its price, or the error.
#
# Example input: tape     Expected output: tape costs 2.00
# Example input: glue     Expected output: Error: Product not found

# products = [
#     {"name": "pen", "price": 1.5},
#     {"name": "tape", "price": 2.0},
#     {"name": "stapler", "price": 7.25},
# ]


# def find_product(products, name):
#     for product in products:
#         if product["name"] == name:
#             return product

#     raise ValueError("Product not found")


# product_name = input("Enter product name: ")

# try:
#     product = find_product(products, product_name)
# except ValueError as error:
#     print(f"Error: {error}")
# else:
#     print(f"{product['name']} costs {product['price']:.2f}")


# Task 4: Using withdraw from Task 2, start with a balance of 100.
# Keep asking the user for an amount until a withdrawal succeeds, then print
# the new balance. Handle BOTH: input that is not a number, and errors from withdraw.
#
# Example inputs: abc, 500, -10, 40
# Expected output:
# Error: Please enter a whole number
# Error: Not enough money
# Error: Amount must be greater than 0
# New balance: 60

# def withdraw(balance, amount):
#     if amount <= 0:
#         raise ValueError("Amount must be greater than 0")
#     if amount > balance:
#         raise ValueError("Not enough money")

#     return balance - amount


# balance = 100

# while True:
#     try:
#         amount = int(input("Enter amount to withdraw: "))
#         new_balance = withdraw(balance, amount)
#     except ValueError as error:
#         if str(error).startswith("invalid literal for int()"):
#             print("Error: Please enter a whole number")
#         else:
#             print(f"Error: {error}")
#     else:
#         balance = new_balance
#         print(f"New balance: {balance}")
#         break

# Task 5: The function below "handles" bad input by printing, instead of raising.
# Run the code and see what happens. Then rewrite the function to raise ValueError,
# rewrite the calling code to catch it, and write a comment explaining
# why raising is better here.

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Raising ValueError is better here because the function cannot produce a valid
# result, so signaling the error lets the caller decide how to handle or display it
# instead of returning None and crashing later when formatting or using the result.
try:
    result = divide(10, 0)
except ValueError as error:
    print(f"Error: {error}")
else:
    print(f"Result: {result:.2f}")