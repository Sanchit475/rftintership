
employees = [
    {"Name": "Alice",   "Age": 25, "Salary": 60000},
    {"Name": "Bob",     "Age": 35, "Salary": 45000},
    {"Name": "Charlie", "Age": 28, "Salary": 70000},
    {"Name": "David",   "Age": 22, "Salary": 52000},
    {"Name": "Eve",     "Age": 31, "Salary": 80000}
]


salary_limit = 50000
age_limit = 30

filtered_employees = [
    emp for emp in employees
    if emp["Salary"] > salary_limit and emp["Age"] < age_limit
]

print("\n========== FILTERED RESULTS ==========\n")

for emp in filtered_employees:
    print(f"Name: {emp['Name']}")
    print(f"Age: {emp['Age']}")
    print(f"Salary: ₹{emp['Salary']}")
    print("-" * 35)

with open("filtered_data.txt", "w") as file:
    for emp in filtered_employees:
        file.write(f"{emp}\n")

print("\n Data saved successfully in 'filtered_data.txt'")