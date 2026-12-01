students = [
    {"name": "Adaeze", "house": "Uyo", "Patronous": "Otter"},
    {"name": "Chizzy", "house": "Lagos", "Patronous": "stag"},
    {"name": "Oba", "house": "Ekiti", "Patronous": "Jack Russell terrrier"},
    {"name": "Fatima", "house": "Ondo", "Patronous": "None"}
]

house = input("House: ").title()

for student in students:
    if student["house"] == house:
        print(student["name"])