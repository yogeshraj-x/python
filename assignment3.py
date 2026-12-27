student_name = "Enter your name"
register_number = "Enter your register number"

values = [
    100,
    45.67,
    "Python",
    False,
    [10, 20, 30],
    3.14,
    "2026",
    True
]

print("Student Name:", student_name)
print("Register Number:", register_number)

print("\n-------- VALUES AND DATA TYPES --------")

for value in values:
    print("Value:", value, "| Data type:", type(value))
