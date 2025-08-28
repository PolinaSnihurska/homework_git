import random
import csv

months = {
    1: "January",
    2: "February",
    3: "March",
    4: "April",
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November",
    12: "December"
}

n_month = random.randint(1, 12)

print(f'Report for {months[n_month]} generated')
print("--- Birthdays ---")

brd_counter = 0
brd_by_dep = {}

ann_counter = 0
ann_by_dep = {}

with open('database.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        date = row["birthday"]
        parts1 = date.split("-")
        if int(parts1[1]) == n_month:
            brd_counter += 1
            dep = row["department"]
            if dep not in brd_by_dep:
                brd_by_dep[dep] = 0
            brd_by_dep[dep] += 1

        hr_date = row["hiring_date"]
        parts2 = hr_date.split("-")
        if int(parts2[1]) == n_month:
            ann_counter += 1
            dep = row["department"]
            if dep not in ann_by_dep:
                ann_by_dep[dep] = 0
            ann_by_dep[dep] += 1

print(f'Total: {brd_counter}')
print("By department:")
for dep, count in brd_by_dep.items():
    print(f"- {dep}: {count}")
print("--- Anniversaries ---")
print(f'Total: {ann_counter}')
print("By department:")
for dep, count in ann_by_dep.items():
    print(f"- {dep}: {count}")
