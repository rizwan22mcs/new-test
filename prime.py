Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
... num = int(input("Enter a number: "))
... 
... 
... 
... if num <= 1:
...     print(f"{num} is not a prime number")
... else:
...     is_prime = True
...     for i in range(1, int(num ** 0.5) + 1):
...         if num % i == 0:
...             is_prime = False
... 
... 
...     if is_prime:
...         print(f"{num} is a prime number")
...     else:
...         print(f"{num} is not a prime number")
