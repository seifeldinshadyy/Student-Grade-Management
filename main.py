# Student Grade Management
students = {
    "Ahmed": 85,
    "Mona": 92,
    "Omar": 67,
    "Sara": 78
}


def calculate_average(grades):
    total = sum(grades.values())
    count = len(grades)
    return total / count


def display_students():
    print("Student Grades")
    print("----------------")

    for name, grade in students.items():
        print(f"{name}: {grade}")


def main():
    display_students()

    average = calculate_average(students)

    print("----------------")
    print(f"Class Average: {average:.2f}")


if __name__ == "__main__":
    main()