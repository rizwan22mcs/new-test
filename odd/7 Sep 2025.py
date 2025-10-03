# Create an empty list to store fruits
fruits = []

print("Enter your favourite fruits one by one.")
print("Type 'done' when you are finished.\n")

while True:
    fruit = input("Enter fruit: ")
    
    if fruit.lower() == "done":   # Stop when user types 'done'
        break
    fruits.append(fruit)         # Add fruit to the list

# Show all entered fruits
print("\nYour favourite fruits are:")
for f in fruits:
    print("-", f)
