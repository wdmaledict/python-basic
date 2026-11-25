# Task 1: Use this list:
# fruits = ["apple", "banana", "cherry", "mango"]
# Print the first fruit, the last fruit (use a negative index),
# and the number of fruits.
#
# Expected output:
# First: apple
# Last: mango
# Count: 4

fruits = ["apple", "banana", "cherry", "mango"]
print(f"First: {fruits[0]}")
print(f"Last: {fruits[-1]}")
print(f"Count: {len(fruits)}")

# Task 2: Using the same fruits list, print each fruit with its number.
#
# Expected output:
# 1. apple
# 2. banana
# 3. cherry
# 4. mango

fruits = ["apple", "banana", "cherry", "mango"]
for i in range(len(fruits)):
    print(f"{i + 1}. {fruits[i]}")

# Task 3: Start with an empty list. Ask the user for 3 items (use a loop),
# add each one to the list, then print every item on its own line.
#
# Example inputs: bread, milk, eggs
# Expected output:
# bread
# milk
# eggs

items = []

for _ in range(3):
    item = input("Items: ")
    items.append(item)

for item in items:
    print(item)    


# Task 4: Use this list:
# numbers = [4, 8, 15, 16, 23, 42]
# Using a loop (not sum() or max()), find and print the sum
# and the largest number.
#
# Expected output:
# Sum: 108
# Largest: 42

numbers = [4, 8, 15, 16, 23, 42]

total = 0
largest = numbers[0]

for n in numbers:
    total += n
    if n > largest: 
        largest = n

print(f"Sum: {total}")
print(f"Largest: {largest}")

# Task 5: Using the fruits list from Task 1, ask the user for a fruit.
# Print "In stock" if it is in the list, otherwise "Not available".
# Ignore uppercase letters and extra spaces.
#
# Example input: " Cherry "    Expected output: In stock
# Example input: "kiwi"        Expected output: Not available

fruits = ["apple", "banana", "cherry", "mango"]

choice = input("Fruit: ").strip().lower()

if choice in fruits:
    print("In stock")
else:
    print("Not available")

# Task 6: Use this list:
# tasks = ["Write report", "Fix bug", "Call client"]
# Print the tasks with their numbers. Then ask the user for a task number
# and change that task so it starts with "DONE: ". Print the list again.
#
# Example input: 2
# Expected output:
# 1. Write report
# 2. Fix bug
# 3. Call client
# 1. Write report
# 2. DONE: Fix bug
# 3. Call client

def print_tasks(tasks):
    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]}")


tasks = ["Write report", "Fix bug", "Call client"]

print_tasks(tasks)

num = int(input("Task number: "))
tasks[num - 1] = f"DONE: {tasks[num - 1]}"

print_tasks(tasks)

