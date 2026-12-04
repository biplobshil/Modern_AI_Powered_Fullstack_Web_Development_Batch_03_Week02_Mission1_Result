
students = []

total = 0
highest = -1
lowest = 101

pass_count = 0
fail_count = 0
aplus_count = 0

# Number of students
n = int(input("Enter number of students: "))

if n <= 0:
    print("No students")

else:
    # Input student information
    for i in range(n):

        print(f"\nStudent {i + 1}")

        name = input("Enter student name: ")

        marks = int(input("Enter marks (0-100): "))

        # Validate marks
        while marks < 0 or marks > 100:
            print("Invalid marks! Enter between 0 and 100.")
            marks = int(input("Enter marks again: "))

        # Grade calculation
        if marks >= 80:
            grade = "A+"
            gpa = 5.00
            aplus_count += 1

        elif marks >= 70:
            grade = "A"
            gpa = 4.00

        elif marks >= 60:
            grade = "A-"
            gpa = 3.50

        elif marks >= 50:
            grade = "B"
            gpa = 3.00

        elif marks >= 40:
            grade = "C"
            gpa = 2.00

        elif marks >= 33:
            grade = "D"
            gpa = 1.00

        else:
            grade = "F"
            gpa = 0.00

        # Pass / Fail
        if marks >= 33:
            pass_count += 1
        else:
            fail_count += 1

        # Update total
        total += marks

        # Highest marks
        if marks > highest:
            highest = marks
            highest_name = name

        # Lowest marks
        if marks < lowest:
            lowest = marks
            lowest_name = name

        # Store student information
        students.append([name, marks, grade, gpa])

    # Display result sheet
    print("\n" + "=" * 55)
    print("              SCHOOL RESULT SHEET")
    print("=" * 55)

    print(f"{'Name':<12}{'Marks':<10}{'Grade':<10}{'GPA':<10}")
    print("-" * 55)

    for student in students:
        name, marks, grade, gpa = student

        print(f"{name:<12}{marks:<10}{grade:<10}{gpa:<10.2f}")

    print("-" * 55)

    # Summary
    average = total / n

    print("\n         RESULT SUMMARY")
    print("=" * 40)

    print(f"Total Students : {n}")
    print(f"Average Marks  : {average:.2f}")
    print(f"Highest Marks  : {highest_name} ({highest})")
    print(f"Lowest Marks   : {lowest_name} ({lowest})")
    print(f"Passed         : {pass_count}")
    print(f"Failed         : {fail_count}")
    print(f"A+ Students    : {aplus_count}")

    print("=" * 40)
