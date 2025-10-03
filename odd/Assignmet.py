# Function to calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"

# Function to safely take marks input (0–100 only)
def get_marks(subject):
    while True:
        try:
            marks = int(input(f"Enter {subject} marks (out of 100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Invalid input! Marks must be between 0 and 100.")
        except ValueError:
            print("❌ Please enter a valid number!")

# Function to validate student name (only letters and spaces allowed)
def get_name():
    while True:
        name = input("Enter student name: ").strip()
        if name.replace(" ", "").isalpha():  # allows alphabets & spaces
            return name
        else:
            print("❌ Invalid name! Only letters are allowed.")

students = []

# Taking input for 5 students
for i in range(5):
    print(f"\nEnter details for Student {i+1}:")
    name = get_name()  # validated name
    
    # Input marks with validation
    eng = get_marks("English")
    urdu = get_marks("Urdu")
    sci = get_marks("Science")
    math = get_marks("Math")
    phy = get_marks("Physics")

    total = eng + urdu + sci + math + phy
    percentage = (total / 500) * 100
    grade = calculate_grade(percentage)
    
    # Store all details in a dictionary
    students.append({
        "name": name,
        "English": eng,
        "Urdu": urdu,
        "Science": sci,
        "Math": math,
        "Physics": phy,
        "Total": total,
        "Percentage": percentage,
        "Grade": grade
    })

# Sort students by total marks (highest first)
students = sorted(students, key=lambda x: x["Total"], reverse=True)

# Assign positions
for idx, student in enumerate(students):
    student["Position"] = idx + 1

# Print result
print("\n========== Student Marksheet ==========")
for student in students:
    print(f"\nPosition: {student['Position']}")
    print(f"Name: {student['name']}")
    print(f"English: {student['English']}")
    print(f"Urdu: {student['Urdu']}")
    print(f"Science: {student['Science']}")
    print(f"Math: {student['Math']}")
    print(f"Physics: {student['Physics']}")
    print(f"Total Marks: {student['Total']} / 500")
    print(f"Percentage: {student['Percentage']:.2f}%")
    print(f"Grade: {student['Grade']}")
    print("--------------------------------------")
