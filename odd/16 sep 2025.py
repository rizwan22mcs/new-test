# Student data (only a few shown here, you can add all)
students = [
    {
      "StudentName": "Ali Khan",
      "Age": 14,
      "Class": "9th",
      "Section": "A",
      "Gender": "Male",
      "RollNo": 1,
      "Marks": {"Math": 90, "English": 85, "Science": 88, "History": 92, "Urdu": 80},
      "Attendance": "95%",
      "TeachBy": ["Mr. Smith", "Mrs. Johnson"]
    },
    {
      "StudentName": "Sara Ahmed",
      "Age": 15,
      "Class": "10th",
      "Section": "B",
      "Gender": "Female",
      "RollNo": 2,
      "Marks": {"Math": 78, "English": 92, "Science": 85, "History": 80, "Urdu": 88},
      "Attendance": "97%",
      "TeachBy": ["Mrs. Johnson", "Mr. Brown"]
    }
]

# Function to calculate total and percentage
def calculate_results(marks):
    total = sum(marks.values())
    percentage = total / len(marks)
    return total, percentage

# Function to print student report
def print_report(student):
    name = student["StudentName"]
    total, percentage = calculate_results(student["Marks"])

    print("===================================")
    print(f"Name       : {name}")
    print(f"Roll No    : {student['RollNo']}")
    print(f"Class      : {student['Class']} - {student['Section']}")
    print(f"Gender     : {student['Gender']}")
    print(f"Attendance : {student['Attendance']}")
    print(f"Teachers   : {', '.join(student['TeachBy'])}")
    print(f"Marks      : {student['Marks']}")
    print(f"Total      : {total}")
    print(f"Percentage : {percentage:.2f}%")

# Loop through all students
for student in students:
    print_report(student)
