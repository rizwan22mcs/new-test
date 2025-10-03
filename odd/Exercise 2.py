
num_list = [33, 42, 5, 66, 77, 22, 16, 79, 36, 62, 78, 43, 88, 39, 53, 67, 89, 11]

count = 0
under_45 = []
over_45 = []
found_index = None

for index, value in enumerate(num_list):
    count += 1

    if value > 45:
        over_45.append(value)
    else:
        under_45.append(value)

    if value == 36:
        found_index = index
        break



if found_index is not None:
    print("Number found at position:", found_index)
else:
    print("Number not found")

print("Total count:", count)



print("Under 45 values:", under_45)
print("Over 45 values:", over_45)
