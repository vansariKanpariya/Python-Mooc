# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 16:25:42 2026

@author: Dell
"""



students = []



for i in range(10):
    print("\nEnter details of Student", i + 1)


    while True:
        roll_no = int(input("Enter Roll Number: "))

        if roll_no > 0:
            break
        else:
            print("Invalid Roll Number! Enter a positive number.")

    while True:
        name = input("Enter Name: ")

        if name.replace(" ", "").isalpha():
            break
        else:
            print("Invalid Name! Enter alphabets only.")

    marks = []

    for j in range(5):
        while True:
            mark = float(input(f"Enter marks for Subject {j + 1}: "))

            if mark >= 0 and mark <= 100:
                marks.append(mark)
                break
            else:
                print("Invalid marks! Please enter marks between 0 and 100.")

    marks = tuple(marks)

  
    student = {
        "roll_no": roll_no,
        "name": name,
        "marks": marks
    }

    students.append(student)



def calculate_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


for student in students:
    total = sum(student["marks"])
    percentage = total / 5
    grade = calculate_grade(percentage)

    student["total"] = total
    student["percentage"] = percentage
    student["grade"] = grade




print("\n" + "=" * 70)
print("STUDENT PERFORMANCE DETAILS")
print("=" * 70)

for student in students:
    print("\nRoll Number :", student["roll_no"])
    print("Name        :", student["name"])
    print("Marks       :", student["marks"])
    print("Total       :", student["total"])
    print("Percentage  :", round(student["percentage"], 2))
    print("Grade       :", student["grade"])



class_average = sum(
    student["percentage"] for student in students
) / len(students)

print("\n" + "=" * 70)
print("CLASS AVERAGE PERCENTAGE:", round(class_average, 2))
print("=" * 70)



highest_percentage = max(
    student["percentage"] for student in students
)

highest_scorers = [
    student["name"]
    for student in students
    if student["percentage"] == highest_percentage
]

print("\nHighest Scorer(s):")
for name in highest_scorers:
    print(name, "-", highest_percentage, "%")



lowest_percentage = min(
    student["percentage"] for student in students
)

lowest_scorers = [
    student["name"]
    for student in students
    if student["percentage"] == lowest_percentage
]

print("\nLowest Scorer(s):")
for name in lowest_scorers:
    print(name, "-", lowest_percentage, "%")



print("\nStudents Scoring Above Class Average:")

above_average = [
    student["name"]
    for student in students
    if student["percentage"] > class_average
]

if above_average:
    for name in above_average:
        print(name)
else:
    print("No student scored above class average.")




print("\nStudents Failed in One or More Subjects:")

failed_students = []

for student in students:
    if any(mark < 40 for mark in student["marks"]):
        failed_students.append(student["name"])

if failed_students:
    for name in failed_students:
        print(name)
else:
    print("No student failed in any subject.")



grade_dict = {
    "A": [],
    "B": [],
    "C": [],
    "D": [],
    "F": []
}

for student in students:
    grade_dict[student["grade"]].append(student["name"])


print("\n" + "=" * 70)
print("STUDENTS ACCORDING TO GRADE")
print("=" * 70)

for grade, names in grade_dict.items():
    print(grade, ":", names)



alphabetical_names = sorted(
    [student["name"] for student in students]
)

print("\nNames in Alphabetical Order:")

for name in alphabetical_names:
    print(name)


highest = -1
second_highest = -1

highest_student = None
second_highest_student = None

for student in students:
    percentage = student["percentage"]

    if percentage > highest:
        second_highest = highest
        second_highest_student = highest_student

        highest = percentage
        highest_student = student

    elif highest > percentage > second_highest:
        second_highest = percentage
        second_highest_student = student

print("\nSecond-Highest Scorer:")

if second_highest_student:
    print(
        second_highest_student["name"],
        "-",
        round(second_highest_student["percentage"], 2),
        "%"
    )
else:
    print("No second-highest scorer available.")




subject_averages = []

for subject_index in range(5):
    total_subject_marks = sum(
        student["marks"][subject_index]
        for student in students
    )

    average = total_subject_marks / len(students)

    subject_averages.append(average)


highest_subject_average = max(subject_averages)
highest_subject_index = subject_averages.index(
    highest_subject_average
)

print("\nSubject-wise Class Averages:")

for i, average in enumerate(subject_averages):
    print(
        f"Subject {i + 1}: {round(average, 2)}"
    )

print(
    "\nSubject with Highest Class Average:",
    f"Subject {highest_subject_index + 1}",
    "-",
    round(highest_subject_average, 2)
)



seen_names = set()
duplicate_names = set()
unique_students = []

for student in students:
    name = student["name"]

    if name in seen_names:
        duplicate_names.add(name)
    else:
        seen_names.add(name)
        unique_students.append(student)


print("\n" + "=" * 70)
print("DUPLICATE STUDENT NAMES")
print("=" * 70)

if duplicate_names:
    print("Duplicate names found:")

    for name in duplicate_names:
        print(name)

    print("\nNumber of duplicate entries:", len(duplicate_names))
else:
    print("No duplicate student names found.")



print("\n" + "=" * 70)
print("ANALYTICS SUMMARY")
print("=" * 70)

print("Class Average       :", round(class_average, 2), "%")
print("Highest Percentage  :", highest_percentage, "%")
print("Lowest Percentage   :", lowest_percentage, "%")
print("Second Highest      :", round(second_highest, 2), "%")
print("Best Subject        :", f"Subject {highest_subject_index + 1}")
print("Duplicate Names     :", duplicate_names)