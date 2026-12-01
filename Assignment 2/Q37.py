# Count the number of digits in an integer
number = abs(int(input("Enter an integer: ")))
count = 0
if number == 0:
    count = 1
else:
    while number > 0:
        count += 1
        number //= 10
print("Number of digits =", count)
