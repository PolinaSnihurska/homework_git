from faker import Faker
import random, csv

fake = Faker()

departments = ["HR", "IT", "Finance", "Marketing", "Sales"]

with open("database.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "hiring_date", "department", "birthday"])

    for _ in range(100):
        name = fake.name()
        hiring_date = fake.date_between(start_date="-10y", end_date="today")
        department = random.choice(departments)
        birthday = fake.date_of_birth(minimum_age=20, maximum_age=60)

        writer.writerow([name, hiring_date, department, birthday])
