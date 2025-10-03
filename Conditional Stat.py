
marks = int(input("Enter your marks: "))


if marks < 0 or marks > 80:
    print("Invalid marks")


elif 70 <= marks <= 80:
    print("Grade: A+")
elif 60 <= marks <= 69:
    print("Grade: A")
elif 51 <= marks <= 59:
    print("Grade: B")
elif 40 <= marks <= 50:
    print("Grade: C")
elif 0 <= marks <= 39:
    print("Grade: No grade assigned")
