"""
Q1 - Student Result Analyzer
Topics: variables, int/float/str, if-elif-else, for loop, list, basic function
"""


def analyze_result(name, roll, marks):
    """
    Analyzes a student's result given their name, roll number,
    and a list of 5 subject marks (floats).
    Prints total, average, grade, and subjects scored below 40.
    """
    # Calculate total and average
    total = sum(marks)
    average = total / len(marks)

    # Assign grade based on average
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    # Print student info, total, average, and grade
    print(f"Student: {name} (Roll: {roll})")
    print(f"Total: {total}, Average: {average}")
    print(f"Grade: {grade}")

    # Find subjects where the student scored below 40
    below_40 = []
    for i in range(len(marks)):
        if marks[i] < 40:
            below_40.append(f"Subject {i + 1}")

    if below_40:
        print(f"Subjects below 40: {', '.join(below_40)}")
    else:
        print("No subjects below 40. Well done!")


# --- Sample Input ---
name = "Aarav"
roll = 101
marks = [88.5, 35.0, 76.0, 92.5, 48.0]

analyze_result(name, roll, marks)
