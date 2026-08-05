# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
n=int(input("Enter Number of Student:"))
for i in range(n):
    print("\nStudent ",i+1)
    roll_no=int(input("Enter Your RollNo: "))
    name=input("Enter Your Name: ")
    age=int(input("Enter Your Age: "))
    marks1=float(input("Enter Marks of python: "))
    marks2=float(input("Enter Marks of Big Data: "))
    marks3=float(input("Enter Marks of Cyber Security: "))

    total = marks1 + marks2 + marks3
    print("Total Marks: ",total)
    percentage=total/3
    print("Percentage: ",percentage)

    if (marks1 > 40 and marks2 > 40 and marks3 > 40):
        print(name, ":", "Pass")
    else:
        print(name, ":", "Fail")

