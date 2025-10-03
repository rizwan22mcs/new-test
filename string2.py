line = "This is a line"

print(line)   

word1 = line[0:4]    # "This"
word2 = line[5:7]    # "is"
word3 = line[8:9]    # "a"
word4 = line[10:14]  # "line"

# Rearrange order
result = word4 + " " + word2 + " " + word3 + " " + word1

print(result)   # Output: line a is This

print(result[::-1])







