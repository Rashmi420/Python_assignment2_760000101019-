# Calculate remainder without using the modulus operator
a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))
if b != 0:
    remainder = a - (a // b) * b
    print("Remainder =", remainder)
else:
    print("Division by zero is not possible.")
