import csv
import statistics

def main():
    scores = []
    students = []

    with open("scores.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
            scores.append(int(row["score"]))

    mean = statistics.mean(scores)
    median = statistics.median(scores)

    top = max(students, key=lambda s: int(s["score"]))
    bottom = min(students, key=lambda s: int(s["score"]))

    print(f"Mean: {mean}")
    print(f"Median: {median}")
    print(f"Top: {top['name']} ({top['score']})")
    print(f"Bottom: {bottom['name']} ({bottom['score']})")

main()