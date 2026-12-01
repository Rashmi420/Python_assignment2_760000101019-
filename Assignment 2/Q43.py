# Print multiplication tables from 1 to 10 using nested loops
for i in range(1, 11):
    print("Table of", i)
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print()
