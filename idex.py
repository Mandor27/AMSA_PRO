"""Simple student grade manager - a small demo project for GitHub."""


def calculate_average(grades):
    """Return the average of a list of grades."""
    return sum(grades) / len(grades) if grades else 0


def get_letter(avg):
    """Convert a numeric average to a letter grade."""
    if avg >= 90:
        return "A"
    if avg >= 80:
        return "B"
    if avg >= 70:
        return "C"
    if avg >= 60:
        return "D"
    return "F"


def main():
    students = {
        "Ahmed": [85, 92, 78],
        "Sara": [95, 98, 100],
        "Omar": [60, 55, 70],
    }
    print("Student Report")
    print("-" * 30)
    for name, grades in students.items():
        avg = calculate_average(grades)
        print(f"{name:<8} average: {avg:6.2f}  grade: {get_letter(avg)}")
    best = max(students, key=lambda n: calculate_average(students[n]))
    print("-" * 30)
    print(f"Top student: {best}")


if __name__ == "__main__":
    main()