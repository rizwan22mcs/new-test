
num_list = [33, 42, 5, 66, 77, 22, 16, 79, 36, 62, 78, 43, 88, 39, 53, 67, 89, 11]

count = 0

for index, value in enumerate(num_list):
    count += 1

    if value > 45:
        print(value, "Over 45")
    else:
        print(value, "Under 45")

    if value == 36:
        print("Number found at position:", index)
        break 

print("Total count:", count)



