# Task 1: Keep asking the user for a whole number until they enter
# a number between 1 and 10 (including 1 and 10). Then print it.
#
# Example inputs: 15, -2, 7
# Expected output:
# You chose 7

while True:
    n = int(input("Enter a number between 1 and 10: "))
    if 1 <= n <= 10:
        break

print(f"You chose {n}")

# Task 2: Keep asking the user for their name until they enter something
# that is not empty (spaces only also count as empty). Then greet them.
#
# Example inputs: "", "   ", "  alex "
# Expected output:
# Hello, alex!

while True:
    name = input("Please provide your name: ").strip()
    if name:
        break

print(f"Hello, {name}!")    


# Task 3: Print the numbers from 1 to 20, each on its own line,
# but skip every number that is divisible by 3. Use continue.
#
# Expected output:
# 1
# 2
# 4
# 5
# 7
# ...
# 20

for i in range(1, 21):
    if i % 3 == 0:
        continue
    print(i)

# Task 4: Keep asking the user for a password until they enter "open sesame".
# After each wrong attempt, print "Wrong password".
# When the password is correct, print "Access granted".
#
# Example inputs: "hello", "Open Sesame", "open sesame"
# Expected output:
# Wrong password
# Wrong password
# Access granted

while True:
    password = input("Enter password: ")
    if password == "open sesame":
        print("Access granted")
        break
    print("Wrong password") 

# Task 5: Go through the numbers from 1 to 100 and find the FIRST number
# that is divisible by both 7 and 9. Print it and stop the loop. Use break.
#
# Expected output:
# 63


for i in range(1, 101):
    if i % 7 == 0 and i % 9 == 0:
        print(i)
        break

# Task 6: Keep asking the user for whole numbers. When they enter 0, stop asking
# and print the sum of all the numbers they entered.
#
# Example inputs: 5, 3, 2, 0
# Expected output:
# 10

total = 0

while True:
    n = int(input("Enter a number: "))
    if n == 0:
        break
    total += n

print(total)
