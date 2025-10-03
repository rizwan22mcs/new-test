
print("Table of 3:")

for i in range(1, 11): 
    print("3 x", i, "=", 3 * i)


# Take number input from the user
num = int(input("Enter a number to print its table: "))

# Print table header
print("Table of", num, "(using range):")

# Use range() to print the table
for i in range(1, 11):   # from 1 to 10
    print(num, "x", i, "=", num * i)


