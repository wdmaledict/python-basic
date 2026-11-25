# Task 1: Print the numbers from 1 to 5, each on its own line.
#
# Expected output:
# 1
# 2
# 3
# 4
# 5

i = 1
while i <= 5:
    print(i)
    i += 1


# Task 2: Count down from 10 to 1, each number on its own line,
# then print "Liftoff!".
#
# Expected output:
# 10
# 9
# ...
# 1
# Liftoff!

i = 10
while i >= 1:
    print(i)
    i -= 1
print("Liftoff!")


# Task 3: Ask the user for a whole number and print "Hello" that many times,
# each on its own line.
#
# Example input: 3
# Expected output:
# Hello
# Hello
# Hello

while True:
    number = int(input("Enter whole number: "))
    if number > 0:
        break

for _ in range(number):
    print("Hello")    


# Task 4: Calculate the sum of all whole numbers from 1 to 100 and print it.
#
# Expected output:
# 5050

total = 0
i = 1

while i <= 100:
    total += i
    i += 1

print(total)

# Task 5: Print all even numbers from 0 to 20 (including 0 and 20)
# on a single line, separated by spaces.
#
# Expected output:
# 0 2 4 6 8 10 12 14 16 18 20

print(0, end="")
i = 2
while i <= 20:
    print(f" {i}", end="")
    i += 2

print()

# Task 6: The code below never stops. Fix it so it prints 1, 2 and 3,
# then write a comment explaining what the bug was.

i = 1
while i <= 3:
    print(i)
    i += 1 
# The variable 'i' was never incremented, causing an infinite loop.
