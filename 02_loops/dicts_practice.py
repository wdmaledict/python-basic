# Task 1: Use this dictionary:
# capitals = {"France": "Paris", "Japan": "Tokyo", "Canada": "Ottawa"}
# Print the capital of Japan. Then add Italy with the capital Rome,
# and print how many entries the dictionary has.
#
# Expected output:
# Tokyo
# 4

capitals = {"France": "Paris", "Japan": "Tokyo", "Canada": "Ottawa"}

print(capitals["Japan"])

capitals["Italy"] = "Rome"

print(len(capitals))

# Task 2: Using the same capitals dictionary, print every country with its capital.
# Use .items().
#
# Expected output:
# France: Paris
# Japan: Tokyo
# Canada: Ottawa
# Italy: Rome

capitals = {"France": "Paris", "Japan": "Tokyo", "Canada": "Ottawa"}
capitals["Italy"] = "Rome"

for country, capital in capitals.items():
    print(f"{country}: {capital}")

# Task 3: Using the same capitals dictionary, ask the user for a country.
# Print its capital, or "Unknown country" if it is not in the dictionary.
# The input should work regardless of uppercase letters and extra spaces.
#
# Example input: "  japan "    Expected output: Tokyo
# Example input: "Spain"       Expected output: Unknown country

capitals = {"France": "Paris", "Japan": "Tokyo", "Canada": "Ottawa"}
capitals["Italy"] = "Rome"

country = input("Country: ").strip().title()

if country in capitals:
    print(capitals[country])
else:
    print("Unknow country")

# Task 4: Use this dictionary:
# stock = {"apple": 5, "banana": 0, "cherry": 12}
# Ask the user for a fruit and a quantity (whole number) to add to the stock.
# If the fruit is already in the dictionary, increase its value.
# If not, add it with that quantity. Then print the new stock for that fruit.
#
# Example input: apple and 3     Expected output: apple: 8
# Example input: kiwi and 4      Expected output: kiwi: 4

stock = {"apple": 5, "banana": 0, "cherry": 12}

fruit = input("Fruit: ").strip().lower()
qty = int(input("Quantity: "))

if fruit in stock:
    stock[fruit] += qty
else:
    stock[fruit] = qty

print(f"{fruit}: {stock[fruit]}")

# Task 5: Ask the user for a word. Build a dictionary that counts
# how many times each letter appears, then print each letter with its count.
#
# Example input: banana
# Expected output:
# b: 1
# a: 3
# n: 2

word = input("Word: ").strip().lower()

counts = {}

for char in word:
    if char in counts:
        counts[char] += 1
    else:
        counts[char] = 1

for char, count in counts.items():
    print(f"{char}: {count}")

# Task 6: Use these two dictionaries:
# prices = {"apple": 1.20, "banana": 0.50, "cherry": 3.00}
# cart = {"apple": 3, "cherry": 2}
# cart shows how many of each fruit the customer is buying.
# Calculate and print the total price, with 2 decimals.
#
# Expected output:
# Total: 9.60

prices = {"apple": 1.20, "banana": 0.50, "cherry": 3.00}
cart = {"apple": 3, "cherry": 2}

total = 0

for fruit, qty in cart.items():
    total += prices[fruit] * qty

print(f"Total: {total:.2f}")