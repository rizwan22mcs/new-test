# Fixed student names and their marks
# Format: "Name": [English, Urdu, Science, Math, Physics]
students_data = {
    "Ali":     [80, 75, 90, 85, 88],
    "Usman":   [78, 82, 85, 80, 79],
    "Waqas":   [60, 65, 70, 68, 72],
    "Rizwan":  [50, 55, 60, 58, 62],
    "Sajjad":  [90, 88, 92, 94, 91]
}

subjects = ["English", "Urdu", "Science", "Math", "Physics"]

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

# Dictionary to hold calculated results
results = {}

for student, marks in students_data.items():
    total = sum(marks)
    percentage = total / (len(marks) * 100) * 100
    grade = calculate_grade(percentage)

    results[student] = {
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

# Sort students by total marks (descending)
ranking = sorted(results.items(), key=lambda x: x[1]["total"], reverse=True)

# Print Results
print("\n===== Student Results (Top 3 Positions) =====")
position = 1
for student, details in ranking:
    if position > 3:  # only top 3
        break
    print(f"\n Position {position}: {student}")
    for i, subject in enumerate(subjects):
        print(f"  {subject}: {details['marks'][i]}")
    print(f"  Total Marks: {details['total']}")
    print(f"  Percentage: {details['percentage']:.2f}%")
    print(f"  Grade: {details['grade']}")
    position += 1
