# Task 1: Ask the user for a price (may have decimals).
# If it is not a number, print "Invalid price".
# Otherwise, print the price with 20% tax added, with 2 decimals.
#
# Example input: 50      Expected output: Price with tax: 60.00
# Example input: fifty   Expected output: Invalid price

try:
    price = float(input("Enter price: "))
except ValueError:
    print("Invalid price")
else:
    print(f"Price with tax: {price * (1 + 20 / 100):.2f}")        


# Task 2: Use this dictionary:
# capitals = {"France": "Paris", "Japan": "Tokyo", "Canada": "Ottawa"}
# Ask the user for a country. If it is not in the dictionary, print "Unknown country".
# Otherwise, print the capital and the number of letters in its name.
# Use try/except/else, not an if with "in".
#
# Example input: Japan    Expected output: Tokyo has 5 letters
# Example input: Spain    Expected output: Unknown country

capitals = {
    "France": "Paris", 
    "Japan": "Tokyo", 
    "Canada": "Ottawa",
    }

country = input("Enter country: ")
try:
    capital = capitals[country]
except KeyError:
    print("Unknown country")
else:
    print(f"{capital} has {len(capital)} letters")        


# Task 3: Ask the user how many minutes a task took (a whole number).
# If it is not a whole number, print "Please enter whole minutes".
# Otherwise, print it in hours and minutes.
#
# Example input: 135     Expected output: 2 h 15 min
# Example input: 2.5     Expected output: Please enter whole minutes

try:
    total_minutes = int(input("How many minutes: "))
except ValueError:
    print("Please enter whole minutes")
else:
    hours = total_minutes // 60
    minutes = total_minutes % 60
    print(f"{hours} h {minutes} min ")        

# Task 4: The code below crashes with NameError for the input "abc".
# Fix it using else, without moving the last print into the try block.
# Then write a comment explaining why it crashed.


try:
    quantity = int(input("Quantity: "))
except ValueError:
    print("Quantity must be a whole number")
else:
    print(f"You ordered {quantity} items")

# It crashed with NameError because int("abc") raised ValueError before quantity could be assigned a value, 
# so quantity never existed when print() ran.    