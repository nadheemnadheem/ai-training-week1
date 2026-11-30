import csv
import json

names = ["Arun", "Priya", "Rahul", "Divya", "Karthick"]

with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

with open("names.txt", "r") as file:
    for number, name in enumerate(file, start=1):
        print(f"{number}.{name.strip()}")

students = [
    {"name": "Arun", "marks": 55},
    {"name": "Priya", "marks": 45},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 80},
    {"name": "Karthick", "marks": 60},
]

with open("students.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(students)

above_60 = []
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for student in reader:
        if int(student["marks"]) > 60:
            above_60.append(f'{student["name"]} ({student["marks"]})')

print("Above 60:", " | ".join(above_60))

with open("students.json", "w") as file:
    json.dump(students, file, indent=2)

with open("students.json", "r") as file:
    data = json.load(file)

try:
    with open("missing.txt", "r") as file:
        file.read()
except FileNotFoundError:
    print("missing.txt -> File Not found")
