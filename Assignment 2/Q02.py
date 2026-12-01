# Demonstrate floor division and modulus operators
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if b != 0:
    print("Floor division =", a // b)
    print("Modulus =", a % b)
else:
    print("Division by zero is not possible.")
