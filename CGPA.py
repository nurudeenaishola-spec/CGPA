import json
import os
import re
from datetime import datetime


def get_grade_and_point(score, scale=5.0):
    """Converts a numeric score (0-100) into a letter grade and grade point on a 5.0 or 4.0 scale."""
    if float(scale) == 4.0:
        if score >= 70:
            return "A", 4
        elif score >= 60:
            return "B", 3
        elif score >= 50:
            return "C", 2
        elif score >= 45:
            return "D", 1
        else:
            return "F", 0

    if score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0


def get_degree_class(cgpa, scale=5.0):
    """Determines the university class of degree on a 5.0 or 4.0 scale."""
    if float(scale) == 4.0:
        if cgpa >= 3.50:
            return "First Class Honours"
        elif cgpa >= 3.00:
            return "Second Class Honours (Upper Division)"
        elif cgpa >= 2.00:
            return "Second Class Honours (Lower Division)"
        elif cgpa >= 1.00:
            return "Third Class Honours"
        else:
            return "Fail / Academic Probation"

    if cgpa >= 4.50:
        return "First Class Honours"
    elif cgpa >= 3.50:
        return "Second Class Honours (Upper Division)"
    elif cgpa >= 2.40:
        return "Second Class Honours (Lower Division)"
    elif cgpa >= 1.50:
        return "Third Class Honours"
    elif cgpa >= 1.00:
        return "Pass"
    else:
        return "Fail / Academic Probation"


def get_valid_int(prompt, min_val=None, max_val=None):
    """Safely gets an integer within an optional range without crashing."""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Error: Value must be at least {min_val}. Try again.")
                continue
            if max_val is not None and value > max_val:
                print(f"Error: Value cannot exceed {max_val}. Try again.")
                continue
            return value
        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")


def get_valid_float(prompt, min_val=0.0, max_val=None):
    """Safely gets a floating-point number within a range without crashing."""
    while True:
        try:
            value = float(input(prompt))
            if value < min_val:
                print(f"Error: Value cannot be less than {min_val}. Try again.")
                continue
            if max_val is not None and value > max_val:
                print(f"Error: Value cannot exceed {max_val}. Try again.")
                continue
            return value
        except ValueError:
            print("Error: Invalid input. Please enter a valid number.")


def collect_courses(num_courses, scale=5.0):
    """Collects details for all courses, warns on duplicate codes, and computes semester totals."""
    courses = []
    seen_codes = set()
    total_units = 0
    total_points = 0

    for i in range(1, num_courses + 1):
        print(f"\n--- Course {i} ---")
        while True:
            code = input("Enter Course Code (e.g., CSC 101): ").strip().upper()
            if not code:
                print("Error: Course code cannot be empty.")
                continue
            if code in seen_codes:
                overwrite = input(f"Warning: '{code}' was already entered. Enter anyway? (y/n): ").strip().lower()
                if overwrite not in ("y", "yes"):
                    continue
            seen_codes.add(code)
            break

        unit = get_valid_int("Enter Credit Unit (e.g., 3): ", min_val=1, max_val=20)
        score = get_valid_float("Enter Score (0 - 100): ", min_val=0.0, max_val=100.0)

        grade, point = get_grade_and_point(score, scale=scale)
        weighted_point = unit * point

        total_units += unit
        total_points += weighted_point

        courses.append({
            "code": code,
            "unit": unit,
            "score": score,
            "grade": grade,
            "point": point,
            "weighted_point": weighted_point,
        })

    return courses, total_units, total_points


def calculate_cgpa(sem_units, sem_points, max_scale=5.0):
    """Calculates CGPA by optionally including previous semester units and points or CGPA."""
    while True:
        has_prev = input("\nDo you have previous semester records to include for CGPA? (y/n): ").strip().lower()
        if has_prev in ("y", "yes"):
            prev_units = get_valid_int("Enter total previous Credit Units: ", min_val=1)
            mode = input("Enter 'p' to input exact previous Total Grade Points or 'c' for previous CGPA: ").strip().lower()
            if mode == "p":
                prev_points = get_valid_float(
                    "Enter previous Total Grade Points: ",
                    min_val=0.0,
                    max_val=float(prev_units * max_scale),
                )
            else:
                prev_cgpa = get_valid_float(
                    f"Enter previous CGPA (0.00 - {max_scale:.2f}): ",
                    min_val=0.0,
                    max_val=float(max_scale),
                )
                prev_points = prev_units * prev_cgpa

            cum_units = prev_units + sem_units
            cum_points = prev_points + sem_points
            return round(cum_points / cum_units, 2), cum_units, round(cum_points, 2)
        elif has_prev in ("n", "no"):
            return round(sem_points / sem_units, 2), sem_units, sem_points
        else:
            print("Error: Please enter 'y' or 'n'.")


def predict_required_gpa(current_units, current_points, planned_units, target_cgpa, max_scale=5.0):
    """Computes the semester GPA needed across planned_units to reach target_cgpa."""
    if planned_units <= 0:
        raise ValueError("planned_units must be positive.")
    total_units = current_units + planned_units
    needed_total_points = target_cgpa * total_units
    required_points = needed_total_points - current_points
    required_gpa = round(required_points / planned_units, 2)

    if required_gpa <= 0.0:
        return {
            "required_gpa": 0.0,
            "achievable": True,
            "message": f"Target {target_cgpa:.2f} is already secured even with 0.00 next semester.",
        }
    if required_gpa > max_scale:
        max_possible = round((current_points + planned_units * max_scale) / total_units, 2)
        return {
            "required_gpa": required_gpa,
            "achievable": False,
            "message": (
                f"Target {target_cgpa:.2f} requires {required_gpa:.2f} (exceeds {max_scale:.2f} scale). "
                f"Maximum achievable CGPA with {planned_units} units is {max_possible:.2f}."
            ),
        }
    return {
        "required_gpa": required_gpa,
        "achievable": True,
        "message": f"You need a semester GPA of {required_gpa:.2f} across {planned_units} units to hit {target_cgpa:.2f}.",
    }


def load_history(history_file="cgpa_history.json"):
    """Loads saved semester records from JSON file."""
    if not os.path.exists(history_file):
        return []
    try:
        with open(history_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (OSError, ValueError):
        return []


def save_history(entry, history_file="cgpa_history.json"):
    """Appends a semester record to JSON history and returns updated list."""
    history = load_history(history_file)
    history.append({**entry, "saved_at": datetime.now().isoformat(timespec="seconds")})
    with open(history_file, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)
    return history


def format_report(name, department, courses, sem_units, sem_points, gpa, cgpa, degree_class, scale=5.0):
    """Formats the academic summary as a clean text report."""
    lines = [
        "=" * 60,
        f"         UNIVERSITY GPA & CGPA RESULT SLIP ({scale:.1f} SCALE)",
        "=" * 60,
        f"Student Name : {name}",
        f"Department   : {department}",
        "-" * 60,
        f"{'Course Code':<15}{'Unit':<8}{'Score':<10}{'Grade':<8}{'Points':<10}",
        "-" * 60,
    ]

    for c in courses:
        lines.append(
            f"{c['code']:<15}{c['unit']:<8}{c['score']:<10.1f}{c['grade']:<8}{c['weighted_point']:<10}"
        )

    lines.extend([
        "-" * 60,
        f"Total Credit Units (Semester) : {sem_units}",
        f"Total Grade Points (Semester) : {sem_points}",
        f"Semester GPA                  : {gpa:.2f}",
        f"Cumulative GPA (CGPA)         : {cgpa:.2f}",
        f"Class of Degree               : {degree_class}",
        "=" * 60,
    ])

    return "\n".join(lines)


def save_to_file(report_text, student_name, output_dir="."):
    """Saves the generated report to a regex-sanitized text file."""
    safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", student_name.strip()).strip("_") or "student"
    filename = os.path.join(output_dir, f"{safe_name}_CGPA_Result.txt")
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(report_text)
        print(f"\nSuccess! Result saved to '{filename}'.")
        return filename
    except OSError as error:
        print(f"\nWarning: Could not save file ({error}).")
        return None


def main():
    try:
        print("=== UNIVERSITY CGPA CALCULATOR ===\n")

        while True:
            name = input("Enter your full name: ").strip()
            if name:
                break
            print("Error: Name cannot be empty.")

        while True:
            department = input("Enter your department: ").strip()
            if department:
                break
            print("Error: Department cannot be empty.")

        scale_choice = input("Choose grading scale (5 for 5.0 [default], 4 for 4.0): ").strip()
        scale = 4.0 if scale_choice == "4" else 5.0

        num_courses = get_valid_int("How many courses are you offering this semester? ", min_val=1, max_val=30)

        courses, sem_units, sem_points = collect_courses(num_courses, scale=scale)
        gpa = round(sem_points / sem_units, 2)
        cgpa, cum_units, cum_points = calculate_cgpa(sem_units, sem_points, max_scale=scale)
        degree_class = get_degree_class(cgpa, scale=scale)

        report = format_report(name, department, courses, sem_units, sem_points, gpa, cgpa, degree_class, scale=scale)
        print("\n" + report)
        save_to_file(report, name)
        save_history({
            "student": name,
            "department": department,
            "scale": scale,
            "semester_units": sem_units,
            "semester_points": sem_points,
            "gpa": gpa,
            "cgpa": cgpa,
            "degree_class": degree_class,
        })

        want_predict = input("\nWould you like to run the Target CGPA Predictor for next semester? (y/n): ").strip().lower()
        if want_predict in ("y", "yes"):
            planned_units = get_valid_int("Planned credit units next semester: ", min_val=1, max_val=40)
            target_cgpa = get_valid_float(f"Target CGPA (0.00 - {scale:.2f}): ", min_val=0.0, max_val=scale)
            prediction = predict_required_gpa(cum_units, cum_points, planned_units, target_cgpa, max_scale=scale)
            print("\nTarget Prediction:", prediction["message"])
    except (KeyboardInterrupt, EOFError):
        print("\n\nExiting CGPA Calculator. Goodbye!")


if __name__ == "__main__":
    main()