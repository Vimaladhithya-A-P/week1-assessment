
import csv

class InvalidSalaryError(Exception):
    pass

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


with open("data/employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    employees = list(reader)


for employee in employees:
    employee["salary"] = int(employee["salary"])


high_salary_names = [employee["name"] for employee in employees if employee["salary"] > 50000]
print(f"\nAbove 50000: {high_salary_names}")


raised_salaries = list(map(lambda employee: round(employee["salary"] * 1.10,2), employees))
print(f"\nSalaries after 10% raise: {raised_salaries}")


chennai_employees = list(filter(lambda employee: employee["city"] == "Chennai", employees))

chennai_names = [employee["name"] for employee in chennai_employees]
print(f"\nChennai: {chennai_names}")


try:
    employee = Employee("Test Employee", -500)

except InvalidSalaryError as error:
    print(f"\nError: {error}")

finally:
    print("Transaction finished")


emp = Employee("Arun", 30000)
print(f"\nAnnual Salary: {emp.annual_salary()}")
print(f"\nEmployee Details: {emp.get_details()}")

manager = Manager("Rahul", 80000, 5)
print(f"\nManager Details: {manager.get_details()}")


print("\nLoop demonstration:")

for employee in employees:
    salary = employee["salary"]

    if salary == 0:
        continue

    if salary > 85000:
        break

    print(f"{employee['name']}: {salary}")


bonus_amount = bonus(50000, 0.1, 1000, 2000, cap=7000)
print(f"\nBonus: {bonus_amount}")
