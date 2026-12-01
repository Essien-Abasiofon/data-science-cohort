import csv
import sys
from statistics import mean, median

def main():
    filename = get_filename()
    students = load_students(filename)

    if not students:
        sys.exit("No valid students found")

    scores = [s["score"] for s in students]

    print(f"Students: {len(students)}")
    print(f"Mean: {mean(scores)}")
    print(f"Median: {median(scores)}")
    print(f"Highest: {get_highest(students)['name']} ({get_highest(students)['score']})")
    print(f"Lowest: {get_lowest(students)['name']} ({get_lowest(students)['score']})")

    write_report(students)
    print("Report saved to report.txt")

def get_filename():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    if not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")
    return sys.argv[1]

def load_students(filename):
    students = []
    try:
        with open(filename) as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    score = int(row["score"])
                except ValueError:
                    print(f'Skipping {row["name"]}: score "{row["score"]}" is not a number')
                    continue
                students.append({
                    "name": row["name"],
                    "course": row["course"],
                    "score": score,
                    "grade": letter(score)
                })
    except FileNotFoundError:
        sys.exit("File does not exist")
    return students

def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def get_highest(students):
    return max(students, key=lambda s: s["score"])

def get_lowest(students):
    return min(students, key=lambda s: s["score"])

def write_report(students):
    sorted_students = sorted(students, key=lambda s: s["score"], reverse=True)
    with open("report.txt", "w") as file:
        for s in sorted_students:
            file.write(f"{s['name']},{s['score']},{s['grade']}\n")

main()