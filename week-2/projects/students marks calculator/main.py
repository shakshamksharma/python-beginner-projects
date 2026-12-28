
# STUDENT MARKS CALCULATOR

# 1. Taking student name as input
name = input("Enter student name: ")

# 2. Taking marks of 5 subjects as input
subjects = ["English", "Physics", "Chemistry", "Biology", "Computer"]
marks = []

for subject in subjects:
    while True:
        mark = float(input(f"Enter marks in {subject}: "))

        if 0 <= mark <= 100:
            marks.append(mark)
            break
        else:
            print("Invalid marks! Please enter marks between 0 and 100.")

# 3. Calculating obtained marks
obtained_marks = sum(marks)

# 4. Calculating total marks
total_marks = len(subjects) * 100

# 5. Calculating percentage
percentage = (obtained_marks / total_marks) * 100

# 6. Calculating grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

# 7. Displaying student result
print("\n------ STUDENT RESULT ------")
print("Student Name:", name)
print("Obtained Marks:", obtained_marks)
print("Total Marks:", total_marks)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
print("----------------------------")


#OUTPUT-----------
# Enter student name: Shaksham
# Enter marks in English: 78
# Enter marks in Physics: 87
# Enter marks in Chemistry: 88
# Enter marks in Biology: 85
# Enter marks in Computer: 78

# ------ STUDENT RESULT ------
# Student Name: Shaksham
# Obtained Marks: 416.0
# Total Marks: 500
# Percentage: 83.2 %
# Grade: A
# ----------------------------