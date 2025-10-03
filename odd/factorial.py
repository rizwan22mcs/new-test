def factorial(n):
    if n == 1:      
        return 1
    else:         
        return n * factorial(n-1)

# Take input from user
num = int(input("Enter a number: "))

print("Factorial of", num, "is:", factorial(num))
