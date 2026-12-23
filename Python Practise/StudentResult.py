# -*- coding: utf-8 -*-
"""
Created on Tue Oct 20 23:02:18 2026

@author: DELL
"""

students = {
    "Asha":[85,90,88],
    "Ravi":[65,72,70],
    "Neha":[92,95,91],
    "Karan":[35,40,38]
}

def calculate_average(*marks):
    if not marks:
        raise ValueError("At least one mark is required")
        
    return sum(marks) / len(marks)

def get_result(average):
    return "Pass" if average >= 40 else "Fail"

def generate_report(students):
    results = []
    
    for name, marks in students.items():
        try:
            if not marks:
                raise ValueError("Marks cannot be empty")
            
            if any(mark < 0 or mark > 100 for mark in marks):
                raise ValueError("Marks must be between 0 and 100")
            
            average = calculate_average(*marks)
            
            results.append({
                "name":name,
                "average":average,
                "result":get_result(average)
                })
            
        except ValueError as error:
            print(f"Skipping {name}:{error}")
            
    results.sort(
        key=lambda student: student["average"],
        reverse=True
        )
            
    for rank, student in enumerate(results,start=1):
        print(
            f"{rank}.{student['name']} | "
            f"Average: {student['average']:.2f} | "
           f"{student['result']}"
         )
            
generate_report(students)