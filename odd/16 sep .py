a = 10   # Global variable

def outer():
    b = 20   # Enclosing variable

    def add(x, y):
        nonlocal b    # refers to outer() variable
        global a      # refers to global variable

        c = x + y
        a = a + 1     # changes global variable
        b = b + 1     # changes outer() variable

        print("Global a =", a)
        print("Nonlocal b =", b)
        return c

    result = add(2, 5)
    print("Result =", result)

outer()
print("Final global a =", a)