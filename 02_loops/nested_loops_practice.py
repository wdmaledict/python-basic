# Task 1: Using nested loops, print a rectangle of stars with 4 rows and 5 columns.
# Do not use "*" * 5, print one star at a time.
#
# Expected output:
# *****
# *****
# *****
# *****

for _ in range(4):
    for _ in range(5):
        print("*", end="")    
    print()        

# Task 2: Print a multiplication grid for the numbers 1 to 5.
# Each row shows the row number multiplied by 1, 2, 3, 4 and 5,
# separated by single spaces.
#
# Expected output:
# 1 2 3 4 5
# 2 4 6 8 10
# 3 6 9 12 15
# 4 8 12 16 20
# 5 10 15 20 25

for row in range(1, 6):
    for col in range(1, 6):
        if col == 1:
            print(row * col, end="")
        else:
            print(f" {row * col}", end="")   
    print()

# Task 3: Ask the user for a height (whole number) and print a triangle of #.
# The first row has 1 #, the second 2, and so on.
#
# Example input: 4
# Expected output:
# #
# ##
# ###
# ####

height = int(input("Enter height: "))

for row in range(1, height + 1):
    for _ in range(row):
        print("#", end="")
    print()

# Task 4: Use this list:
# students = [
#     {"name": "Ana", "grades": [5, 4, 5]},
#     {"name": "Ben", "grades": [3, 4, 4]},
#     {"name": "Cleo", "grades": [5, 5, 5]},
# ]
# For each student, calculate the average of their grades using a loop
# (not sum()), and print it with 1 decimal.
#
# Expected output:
# Ana: 4.7
# Ben: 3.7
# Cleo: 5.0

students = [
    {"name": "Ana", "grades": [5, 4, 5]},
    {"name": "Ben", "grades": [3, 4, 4]},
    {"name": "Cleo", "grades": [5, 5, 5]},
]

for student in students:
    total = 0
    for grade in student["grades"]:
        total += grade

    if len(student["grades"]) > 0:
        average = total / len(student["grades"])
        print(f"{student['name']}: {average:.1f}")
    else:
        print(f"{student['name']}: N/A")  


# Task 5: Use these lists:
# colors = ["red", "green", "blue"]
# sizes = ["S", "M"]
# Print every combination of color and size.
#
# Expected output:
# red S
# red M
# green S
# green M
# blue S
# blue M

colors = ["red", "green", "blue"]
sizes = ["S", "M"]

for color in colors:
    for size in sizes:
        print(f"{color} {size}")

# Task 6: Use this list:
# numbers = [3, 7, 1, 7, 9, 3]
# Using nested loops, compare every number with every OTHER number
# that comes after it in the list, and print each match.
#
# Expected output:
# Duplicate found: 3
# Duplicate found: 7

numbers = [3, 7, 1, 7, 9, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] == numbers[j]:
            print(f"Duplicate found: {numbers[i]}")