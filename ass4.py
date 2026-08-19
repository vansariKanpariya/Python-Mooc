# -*- coding: utf-8 -*-
"""
Created on Thu Aug 13 16:16:49 2026

@author: Dell
"""


import numpy as np

batch = input("Enter Batch Information: ")

batch = batch.strip()

batch_parts = batch.split("-")
department = batch_parts[-1].replace("_", " ")

print("\nBatch Name       :", batch)
print("Department Name  :", department)

subjects = (
    "Python",
    "Database",
    "Networking",
    "Operating System",
    "Web Development"
)

print("\nCompulsory Subjects:")
for subject in subjects:
    print(subject)

student_names = []

for i in range(10):
    while True:
        name = input(f"\nEnter name of Student {i + 1}: ")

        if name.strip() and name.replace(" ", "").isalpha():
            student_names.append(name.strip())
            break
        else:
            print("Invalid name! Enter alphabets only.")

roll_numbers = range(1, 11)

print("\n" + "=" * 50)
print("STUDENT ROLL NUMBERS")
print("=" * 50)

for roll, name in zip(roll_numbers, student_names):
    print("Roll Number:", roll, " Name:", name)

marks = []

print("\nEnter marks out of 100:")

for i in range(10):

    print("\nStudent:", student_names[i])

    student_marks = []

    for j in range(5):

        while True:
            try:
                mark = float(
                    input(f"Enter marks for {subjects[j]}: ")
                )

                if 0 <= mark <= 100:
                    student_marks.append(mark)
                    break
                else:
                    print(
                        "Invalid marks! "
                        "Marks must be between 0 and 100."
                    )

            except ValueError:
                print("Please enter a valid number.")

    marks.append(student_marks)

marks = np.array(marks)

print("\nMarks Array:")
print(marks)

print("Array Shape:", marks.shape)

total_marks = np.sum(marks, axis=1)

percentage = total_marks / 5

subject_averages = np.mean(marks, axis=0)

highest_marks = np.max(marks)
lowest_marks = np.min(marks)


print("\n" + "=" * 60)
print("ACADEMIC PERFORMANCE ANALYSIS")
print("=" * 60)

print("\nTotal Marks of Students:")

for i in range(10):
    print(
        student_names[i],
        ":",
        total_marks[i]
    )


print("\nPercentage of Students:")

for i in range(10):
    print(
        student_names[i],
        ":",
        round(percentage[i], 2),
        "%"
    )

print("\nSubject Average Marks:")

for i in range(5):
    print(
        subjects[i],
        ":",
        round(subject_averages[i], 2)
    )

print("\nHighest Marks Obtained:", highest_marks)
print("Lowest Marks Obtained:", lowest_marks)

highest_total = np.max(total_marks)

highest_students = np.where(
    total_marks == highest_total
)[0]

print("\nHighest Scoring Student(s):")

for index in highest_students:
    print(
        student_names[index],
        "-",
        total_marks[index]
    )

lowest_total = np.min(total_marks)

lowest_students = np.where(
    total_marks == lowest_total
)[0]

print("\nLowest Scoring Student(s):")

for index in lowest_students:
    print(
        student_names[index],
        "-",
        total_marks[index]
    )

class_average = np.mean(percentage)

print(
    "\nOverall Class Average Percentage:",
    round(class_average, 2),
    "%"
)

highest_subject_index = np.argmax(subject_averages)

lowest_subject_index = np.argmin(subject_averages)

print(
    "\nSubject with Highest Average:",
    subjects[highest_subject_index],
    "-",
    round(subject_averages[highest_subject_index], 2)
)

print(
    "Subject with Lowest Average:",
    subjects[lowest_subject_index],
    "-",
    round(subject_averages[lowest_subject_index], 2)
)

first_three_last_two = marks[:3, -2:]

print("\nMarks of First 3 Students in Last 2 Subjects:")
print(first_three_last_two)

search_subject = input(
    "\nEnter subject to search: "
).strip()

# Case-insensitive searching
subject_lower = [subject.lower() for subject in subjects]

if search_subject.lower() in subject_lower:

    subject_index = subject_lower.index(
        search_subject.lower()
    )

    print(
        "Subject Found:",
        subjects[subject_index]
    )

    print(
        "Index:",
        subject_index
    )

else:
    print("Subject does not exist.")

distinction_students = []

for i in range(10):

    if percentage[i] >= 85:
        distinction_students.append(
            student_names[i]
        )

print("\nDistinction Students:")

if distinction_students:

    for name in distinction_students:
        print(name)

else:
    print("No distinction students.")

failed_students = []

for i in range(10):

    if np.any(marks[i] < 40):
        failed_students.append(
            student_names[i]
        )

print("\nStudents Failed in One or More Subjects:")

if failed_students:

    for name in failed_students:
        print(name)

else:
    print("No failed students.")

above_average_students = []

for i in range(10):

    if percentage[i] > class_average:
        above_average_students.append(
            student_names[i]
        )

print("\nStudents Above Class Average:")

if above_average_students:

    for name in above_average_students:
        print(name)

else:
    print("No student scored above class average.")

reversed_names = student_names[::-1]

print("\nReversed Student Names:")

for name in reversed_names:
    print(name)

alphabetical_names = sorted(student_names)

print("\nAlphabetical Order:")

for name in alphabetical_names:
    print(name)

print("\n")
print("=" * 70)
print("             ACADEMIC PERFORMANCE REPORT")
print("=" * 70)

print("Batch Name                :", batch)
print("Department Name           :", department)
print("Total Number of Students :", len(student_names))
print(
    "Class Average Percentage  :",
    round(class_average, 2),
    "%"
)

print(
    "Highest Scoring Student  :",
    ", ".join(
        student_names[i]
        for i in highest_students
    )
)

print(
    "Lowest Scoring Student   :",
    ", ".join(
        student_names[i]
        for i in lowest_students
    )
)

print(
    "Subject with Highest Avg :",
    subjects[highest_subject_index]
)

print(
    "Subject with Lowest Avg  :",
    subjects[lowest_subject_index]
)

print(
    "Number of Distinction    :",
    len(distinction_students)
)

print(
    "Number of Failed Students:",
    len(failed_students)
)

print("=" * 70)
print("                 END OF REPORT")
print("=" * 70)