# Program to check the  word is palindrome or not

# Taking input from userword
word = input("Enter a word: ")

# Convert lowercase
word = word.lower()
print(word)


if list(word) == list(reversed(word)):
    print(f"Yes, '{word}' is a palindrome.")
else:
    print(f"No, '{word}' is not a palindrome.")
    