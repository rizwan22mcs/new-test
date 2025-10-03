class Calculator:
    
    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        if b == 0:
            return "Error"
        return a / b
    
calc = Calculator()




print(calc.add(10, 5))   
print(calc.sub(10, 5))   
print(calc.mul(10, 5))   
print(calc.div(10, 5))   
print(calc.div(10, 34))
               
               means that in your code there is an invisible character that Python does not allow.

U+00A0 is a non-breaking space (NBSP).

It looks like a normal space " " but it is not the same.

Python only allows the standard ASCII space (U+0020) for indentation and spacing.