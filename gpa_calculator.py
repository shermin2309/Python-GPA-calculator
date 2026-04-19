#!/usr/bin/env python3
"""
GPA Calculator
A command-line tool to calculate your GPA by entering courses, credits, and grades.
"""

GRADE_POINTS = {
    "A+": 4.0, "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D+": 1.3, "D": 1.0, "D-": 0.7,
    "F":  0.0,
}

def get_standing(gpa):
    if gpa >= 3.9: return "Summa Cum Laude"
    if gpa >= 3.7: return "Magna Cum Laude"
    if gpa >= 3.5: return "Cum Laude"
    if gpa >= 3.0: return "Good Standing"
    if gpa >= 2.0: return "Satisfactory"
    return "Academic Probation Risk"

def print_header():
    print("\n" + "=" * 50)
    print("           GPA CALCULATOR")
    print("=" * 50)

def print_grades_table():
    print("\nAvailable grades:")
    grades = list(GRADE_POINTS.items())
    for i in range(0, len(grades), 4):
        row = grades[i:i+4]
        print("  " + "   ".join(f"{g:<3} = {p:.1f}" for g, p in row))

def get_grade():
    while True:
        grade = input("  Grade (e.g. A, B+, C-): ").strip().upper()
        if grade in GRADE_POINTS:
            return grade
        print(f"  Invalid grade. Choose from: {', '.join(GRADE_POINTS.keys())}")

def get_credits():
    while True:
        try:
            credits = float(input("  Credits (e.g. 3): ").strip())
            if 0.5 <= credits <= 12:
                return credits
            print("  Credits must be between 0.5 and 12.")
        except ValueError:
            print("  Please enter a valid number.")

def display_summary(courses):
    if not courses:
        print("\n  No courses added yet.")
        return

    total_credits = sum(c["credits"] for c in courses)
    total_points = sum(c["credits"] * GRADE_POINTS[c["grade"]] for c in courses)
    gpa = total_points / total_credits if total_credits > 0 else 0.0

    print("\n" + "-" * 50)
    print(f"  {'COURSE':<22} {'CREDITS':>7}  {'GRADE':>5}  {'POINTS':>6}")
    print("-" * 50)
    for c in courses:
        pts = GRADE_POINTS[c["grade"]] * c["credits"]
        print(f"  {c['name']:<22} {c['credits']:>7.1f}  {c['grade']:>5}  {pts:>6.2f}")
    print("-" * 50)
    print(f"  {'TOTAL':<22} {total_credits:>7.1f}  {'':>5}  {total_points:>6.2f}")
    print(f"\n  GPA:      {gpa:.2f}")
    print(f"  Standing: {get_standing(gpa)}")
    print("-" * 50)

def main():
    print_header()
    print_grades_table()

    courses = []

    while True:
        print("\nOptions: [A]dd course | [V]iew summary | [R]emove course | [Q]uit")
        choice = input("Choice: ").strip().upper()

        if choice == "A":
            print("\n--- Add Course ---")
            name = input("  Course name: ").strip() or f"Course {len(courses)+1}"
            credits = get_credits()
            grade = get_grade()
            courses.append({"name": name, "credits": credits, "grade": grade})
            print(f"  Added: {name} ({credits} cr, {grade})")

        elif choice == "V":
            display_summary(courses)

        elif choice == "R":
            if not courses:
                print("  No courses to remove.")
                continue
            display_summary(courses)
            try:
                idx = int(input("\n  Enter course number to remove (1-based): ")) - 1
                if 0 <= idx < len(courses):
                    removed = courses.pop(idx)
                    print(f"  Removed: {removed['name']}")
                else:
                    print("  Invalid number.")
            except ValueError:
                print("  Please enter a valid number.")

        elif choice == "Q":
            if courses:
                display_summary(courses)
            print("\nGoodbye!\n")
            break

        else:
            print("  Invalid option. Please choose A, V, R, or Q.")

if __name__ == "__main__":
    main()
