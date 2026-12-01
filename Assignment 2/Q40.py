# Print all prime numbers within a given range
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
for number in range(max(2, start), end + 1):
    is_prime = True
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break
    if is_prime:
        print(number)
