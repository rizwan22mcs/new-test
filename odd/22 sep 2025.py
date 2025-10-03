import json

# Functions
def load_data(filename):
    """Load school data from JSON file"""
    with open(filename, "r") as f:
        return json.load(f)

def save_results(filename, data):
    """Save results to a file"""
    with open(filename, "w") as f:
        f.write(data)

def separate_school_and_students(data):
    """Return school info and student list separately"""
    school_info = {
        "School Name": data[0]["schoolName"],
        "Location": data[0]["location"]
    }
    students = data[0]["students"]
    return school_info, students

def calculate_class_stats(students):
    """Calculate highest, lowest, average marks, pass/fail per class"""
    class_stats = {}

    for student in students:
        class_name = student["Class"]
        total_marks = sum(student["Marks"].values())
        subjects = student["Marks"]

        # Initialize dictionary for class if not exists
        if class_name not in class_stats:
            class_stats[class_name] = {
                "highest": total_marks,
                "lowest": total_marks,
                "marks_list": [],
                "pass": 0,
                "fail": 0
            }

        # Update highest and lowest
        if total_marks > class_stats[class_name]["highest"]:
            class_stats[class_name]["highest"] = total_marks
        if total_marks < class_stats[class_name]["lowest"]:
            class_stats[class_name]["lowest"] = total_marks

        # Add to marks list
        class_stats[class_name]["marks_list"].append(total_marks)

        # Check pass/fail
        if all(mark >= 40 for mark in subjects.values()):
            class_stats[class_name]["pass"] += 1
        else:
            class_stats[class_name]["fail"] += 1

    # Calculate averages
    for cls, stats in class_stats.items():
        stats["average"] = sum(stats["marks_list"]) / len(stats["marks_list"])

    return class_stats

def calculate_overall_pass_fail(students):
    """Overall pass and fail counts"""
    total_pass = 0
    total_fail = 0
    for student in students:
        if all(mark >= 40 for mark in student["Marks"].values()):
            total_pass += 1
        else:
            total_fail += 1
    return total_pass, total_fail


# Main Program
def main():
    # Load JSON file 
    data = load_data("school.json")

    # Separate school and student data
    school_info, students = separate_school_and_students(data)

    # Calculate statistics
    class_stats = calculate_class_stats(students)
    overall_pass, overall_fail = calculate_overall_pass_fail(students)

    # Prepare output text
    output = []
    output.append("---- School Information ----")
    for k, v in school_info.items():
        output.append(f"{k}: {v}")

    output.append("\n---- Class Statistics ----")
    for cls, stats in class_stats.items():
        output.append(f"\nClass: {cls}")
        output.append(f"  Highest Marks: {stats['highest']}")
        output.append(f"  Lowest Marks: {stats['lowest']}")
        output.append(f"  Average Marks: {stats['average']:.2f}")
        output.append(f"  Pass Students: {stats['pass']}")
        output.append(f"  Fail Students: {stats['fail']}")

    output.append("\n---- Overall Result ----")
    output.append(f"Total Pass: {overall_pass}")
    output.append(f"Total Fail: {overall_fail}")

    # Save results to file
    save_results("school_report.txt", "\n".join(output))    

    # Also print results
    print("\n".join(output))


# Run program
if __name__ == "__main__":
    main()