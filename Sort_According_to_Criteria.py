students = [
    {"name": "michal", "marks": 56},
    {"name": "john", "marks": 100},
    {"name": "abbas", "marks": 98},
    {"name": "jordan", "marks": 45}
]

students.sort(key=lambda x: (-x["marks"], x["name"]))

for student in students:
    print(student["name"], student["marks"])