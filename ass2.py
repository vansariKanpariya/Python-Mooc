# -*- coding: utf-8 -*-
"""
Created on Wed Jul 29 17:11:47 2026

@author: Dell
"""

marks = []

print("Enter marks of 10 students:")
for i in range(10):
    mark = float(input(f"Enter marks of student {i + 1}: "))
    marks.append(mark)


marks_tuple = tuple(marks)

students = {}

print("\nEnter names of 10 students:")
for i in range(10):
    name = input(f"Enter name of student {i + 1}: ")
    students[name] = marks[i]


highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)


print("\n--- Results ---")
print("Marks List:", marks)
print("Marks Tuple:", marks_tuple)
print("Student Dictionary:", students)

print("\nHighest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", average)

print("\nStudents Scoring Above Average:")
for name, mark in students.items():
    if mark > average:
        print(f"{name} : {mark}")

unique_marks = set(marks)

print("\nUnique Marks (Duplicates Removed):")
print(unique_marks)