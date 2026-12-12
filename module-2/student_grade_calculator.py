
# Student Grade Calculator
# CSD 325 - Module 2.2 Assignment

def calculate_average(grade1, grade2, grade3):
    """Calculate the average of three grades."""
    total = grade1 + grade2 + grade3
    average = total / 3
    return average


def determine_letter_grade(average):
    """Determine the letter grade based on the average."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def main():
    """Collect grades and display the final result."""
    print("===== STUDENT GRADE CALCULATOR =====")

    grade1 = float(input("Enter the first grade: "))
    grade2 = float(input("Enter the second grade: "))
    grade3 = float(input("Enter the third grade: "))

    average = calculate_average(grade1, grade2, grade3)
    letter = determine_letter_grade(average)

    print("\n===== FINAL RESULTS =====")
    print(f"Average: {average:.2f}%")
    print(f"Letter Grade: {letter}")


if __name__ == "__main__":
    main()
