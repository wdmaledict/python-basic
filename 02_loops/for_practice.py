# Task 1: Print the multiplication table for 7, from 1 to 10.
#
# Expected output:
# 7 x 1 = 7
# 7 x 2 = 14
# ...
# 7 x 10 = 70

for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

# Task 2: Print all odd numbers from 1 to 19 (including 19), each on its own line.
#
# Expected output:
# 1
# 3
# ...
# 19

for i in range(1, 20, 2):
    print(i)


# Task 3: Print a row of 10 hash signs on a single line, using a loop.
#
# Expected output:
# ##########

for _ in range(10):
    print("#", end="")
print()    

# Task 4: Ask the user for a whole number n.
# Print the sum of the squares of all numbers from 1 to n.
#
# Example input: 3      Expected output: 14      (because 1 + 4 + 9)
# Example input: 5      Expected output: 55

n = int(input("Enter whole number: "))

total = 0
for i in range(1, n + 1):
    total += i * i
print(total)    

# Task 5: Ask the user for a word and print each letter on its own line.
#
# Example input: cat
# Expected output:
# c
# a
# t

word = input("Enter word: ")

for letter in word:
    print(letter)

# Task 6: Print the numbers from 20 down to 0, counting by 5, on a single line,
# separated by commas and spaces. No comma or space after the last number.
#
# Expected output:
# 20, 15, 10, 5, 0

for i in range(20, -1, -5):
    if i > 0:
        print(i, end=", ")
    else:
        print(i)