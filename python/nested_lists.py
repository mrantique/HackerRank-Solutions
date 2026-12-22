# HackerRank - Nested Lists

students = []

# Collect student names and scores in a nested list
for _ in range(int(input())):
    student_name = input()
    student_score = float(input())
    students.append([student_name, student_score])

# Extract all student grades
all_grades = [student[1] for student in students]

# Remove duplicate grades and find the second lowest grade
second_lowest_grade = sorted(set(all_grades))[1]

student_names = []

# Collect names of students with the second lowest grade
for student_name, student_score in students:
    if student_score == second_lowest_grade:
        student_names.append(student_name)

# Print names in alphabetical order
for name in sorted(student_names):
    print(name)