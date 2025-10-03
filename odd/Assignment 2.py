# Function to calculate grade
def calculate_grade(percentage):
    if percentage >= 80:
        return "A+"
    elif percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

students = []

# Input for 5 students
for i in range(5):
    while True:
        name = input(f"Enter name of student {i+1}: ")
        if name.isalpha():   # only alphabets allowed
            break
        else:
            print("❌ Invalid input! Name must contain only alphabets.")
    
    marks = {}
    total = 0
    subjects = ["English", "Urdu", "Science", "Math", "Physics"]
    
    for sub in subjects:
        while True:
            try:
                mark = int(input(f"Enter marks of {sub} for {name} (out of 100): "))
                if 0 <= mark <= 100:
                    marks[sub] = mark
                    total += mark
                    break
                else:
                    print("❌ Marks must be between 0 and 100.")
            except ValueError:
                print("❌ Please enter a valid number.")
    
    percentage = total / len(subjects)
    grade = calculate_grade(percentage)
    
    students.append({
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    })

# Sort students by total marks (descending for position)
students.sort(key=lambda x: x["total"], reverse=True)

# Assign positions
for idx, student in enumerate(students, start=1):
    student["position"] = idx

# Print Marksheet
print("\n===== STUDENT MARKSHEET WITH POSITIONS =====")
for student in students:
    print(f"\nPosition: {student['position']}")
    print(f"Name: {student['name']}")
    for sub, mark in student["marks"].items():
        print(f"  {sub}: {mark}")
    print(f"Total Marks: {student['total']}")
    print(f"Percentage: {student['percentage']:.2f}%")
    print(f"Grade: {student['grade']}")
    print("-" * 40)
