"""
Program Name: UPC Validator
Author: Safiyo Mohamed
Purpose: Validate a 12-digit UPC-A code using check digit calculation
Starter Code: None
Date: 06/21/2026
"""
def find_UPC(first_11_digits):
    odd_sum = (
        int(first_11_digits[0]) +
        int(first_11_digits[2]) +
        int(first_11_digits[4]) +
        int(first_11_digits[6]) +
        int(first_11_digits[8]) +
        int(first_11_digits[10])
    )

    odd_sum = odd_sum * 3

    even_sum = (
        int(first_11_digits[1]) +
        int(first_11_digits[3]) +
        int(first_11_digits[5]) +
        int(first_11_digits[7]) +
        int(first_11_digits[9])
    )

    total = odd_sum + even_sum

    m = total % 10

    if m == 0:
        return 0
    else:
        return 10 - m
    upc = input("Enter a 12-digit UPC: ")

while len(upc) != 12 or not upc.isdigit():
    print("Invalid input. Please enter exactly 12 digits.")
    upc = input("Enter a 12-digit UPC: ")
    first_11 = upc[:11]
provided_check_digit = int(upc[11])

expected_check_digit = find_UPC(first_11)

print()
print("The expected check digit is:", expected_check_digit)
print()

if expected_check_digit == provided_check_digit:
    print("This is a VALID UPC.")
else:
    print("This is an INVALID UPC.")
    