# ===============================
# Student Grade Analyzer
# ===============================

def calculate_average(marks):
    return sum(marks) / len(marks)

def student_report(students):
    averages = {}

    # Calculate average marks for each student
    for name, marks in students.items():
        avg = calculate_average(marks)
        averages[name] = avg

    # Identify highest and lowest scoring students
    highest_student = max(averages, key=averages.get)
    lowest_student = min(averages, key=averages.get)

    # Calculate overall class average
    class_average = sum(averages.values()) / len(averages)

    # Display Report
    print("\n========== STUDENT GRADE REPORT ==========")

    print("\nAverage Marks of Each Student:")
    for student, avg in averages.items():
        print(f"{student}: {avg:.2f}")

    print("\nHighest Scoring Student:")
    print(f"{highest_student} with average {averages[highest_student]:.2f}")

    print("\nLowest Scoring Student:")
    print(f"{lowest_student} with average {averages[lowest_student]:.2f}")

    print(f"\nOverall Class Average: {class_average:.2f}")
    print("==========================================")

# ===============================
# Student Data (Dictionary)
# ===============================

students = {
    "Ravi": [85, 78, 92],
    "Anita": [88, 90, 79],
    "Kumar": [70, 75, 72],
    "Divya": [95, 91, 89]
}

# Run the analyzer
student_report(students)
# ===================================================================

# # =====================================
# # Advanced Student Grade Analyzer
# # =====================================

# def calculate_average(marks):
#     return sum(marks) / len(marks)

# def get_student_data():
#     students = {}
#     n = int(input("Enter number of students: "))

#     for i in range(n):
#         name = input("\nEnter student name: ")
#         marks = []

#         for j in range(3):
#             mark = float(input(f"Enter mark {j+1}: "))
#             marks.append(mark)

#         students[name] = marks

#     return students

# def generate_report(students):
#     averages = {}

#     for name, marks in students.items():
#         avg = calculate_average(marks)
#         averages[name] = avg

#     highest_student = max(averages, key=averages.get)
#     lowest_student = min(averages, key=averages.get)
#     class_average = sum(averages.values()) / len(averages)

#     print("\n===============================")
#     print("      STUDENT GRADE REPORT")
#     print("===============================")

#     print("\nStudent Name\tAverage Marks")
#     print("-------------------------------")

#     for student, avg in averages.items():
#         print(f"{student}\t\t{avg:.2f}")

#     print("\nHighest Scoring Student:", highest_student, f"({averages[highest_student]:.2f})")
#     print("Lowest Scoring Student:", lowest_student, f"({averages[lowest_student]:.2f})")
#     print(f"Overall Class Average: {class_average:.2f}")

#     print("\n===============================")

# # Main Program
# students = get_student_data()
# generate_report(students)


# # Enter number of students: 3
# # Enter student name: Ravi
# # Enter mark 1: 80
# # Enter mark 2: 85
# # Enter mark 3: 90
