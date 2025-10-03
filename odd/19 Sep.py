import json

# Your JSON data (copy-paste the big JSON into this string)
data = [
{
  "schoolName": "Greenwood High School",
  "location": "New York",
  "students": [
    {
      "StudentName": "Ali Khan",
      "Age": 14,
      "Class": "9th",
      "Section": "A",
      "Gender": "Male",
      "RollNo": 1,
      "school": "Greenwood High School",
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
      "school": "Greenwood High School",
      "Marks": {"Math": 78, "English": 92, "Science": 85, "History": 80, "Urdu": 88},
      "Attendance": "97%",
      "TeachBy": ["Mrs. Johnson", "Mr. Brown"]
    }
    # 👉 Add the rest of your student data here...
  ]
}
]

# Access the students
students = data[0]["students"]

# Process each student
for student in students:
    name = student["StudentName"]
    marks = student["Marks"]
    total = sum(marks.values())                # total marks
    percentage = total / len(marks)            # average (since each subject is out of 100)

    print("===================================")
    print(f"Name       : {name}")
    print(f"Roll No    : {student['RollNo']}")
    print(f"Class      : {student['Class']} - {student['Section']}")
    print(f"Gender     : {student['Gender']}")
    print(f"Attendance : {student['Attendance']}")
    print(f"Teachers   : {', '.join(student['TeachBy'])}")
    print(f"Marks      : {marks}")
    print(f"Total      : {total}")
    print(f"Percentage : {percentage:.2f}%")
