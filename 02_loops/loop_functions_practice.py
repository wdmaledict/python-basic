# # Task 1: Write a function get_positive_number() that keeps asking the user
# # for a whole number until it is greater than 0, then returns it.
# # Use return inside the loop (no break).
# # In main, call it and print the result.
# #
# # Example inputs: -3, 0, 8
# # Expected output:
# # You entered 8

# def main():
#     number = get_positive_num()
#     print(f"You entered {number}")

# def get_positive_num():
#     while True:
#         n = int(input("Enter positive number: "))  
#         if n > 0:
#             return n

# main()          

# # Task 2: Write a function get_number_in_range(low, high) that keeps asking
# # the user for a whole number until it is between low and high (including both),
# # then returns it.
# # In main, use it to ask for a rating from 1 to 5 and print it.
# #
# # Example inputs: 9, 0, 4
# # Expected output:
# # Rating: 4/5

# def main():
#     rating = get_number_in_range(1, 5)
#     print(f"Rating: {rating}/5")

# def get_number_in_range(low, high):
#     while True:
#         n = int(input(f"Enter number ({low}-{high}): ")) 
#         if low <= n <= high:
#             return n

# main()        

# # Task 3: Write a function print_row(width) that prints width hash signs on one line.
# # In main, ask the user for a width using get_positive_number()
# # (copy it from Task 1) and call print_row with it.
# #
# # Example input: 6
# # Expected output:
# # ######

# def main():
#     width = get_positive_number()
#     print_row(width)

# def get_positive_number():
#     while True:
#         n = int(input("Width: "))  
#         if n > 0:
#             return n

# def print_row(width):
#     print("#" * width)        

# main()

# # Task 4: Write a function ask_password() that keeps asking for a password
# # until the user enters "open sesame", and RETURNS how many attempts it took.
# # In main, call it and print the result.
# #
# # Example inputs: "abc", "Open sesame", "open sesame"
# # Expected output:
# # Access granted after 3 attempts

# def main():
#     attempts = ask_password()
#     print(f"Access granted after {attempts} attempts")

# def ask_password():
#     attempts = 0
#     while True:
#         password = input("Enter password: ")
#         attempts += 1
#         if password == "open sesame":
#             return attempts

# main()        

# # Task 5: Write a function sum_until_zero() that keeps asking the user
# # for whole numbers until they enter 0, and RETURNS the sum.
# # In main, call it and print the result.
# #
# # Example inputs: 4, 6, 10, 0
# # Expected output:
# # Total: 20

def main():
    total = sum_until_zero()
    print(f"Total: {total}")

def sum_until_zero():
    total = 0
    while True:
        n = int(input("Number: "))
        if n == 0:
            return total
        total += n

main()        