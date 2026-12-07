
import csv
import json
import os
from dotenv import load_dotenv
import requests


load_dotenv()
api_key = os.getenv("API_KEY")
print(f"\nAPI_KEY: {api_key}")

employees = []

with open("../data/input/employees.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:
        employees.append(row)

print(f"\nRows read: {len(employees)}")


with open("../output/employees.json", "w") as file:

    json.dump(employees, file, indent=4)

print(f"\nemployees.json created successfully")


high_earners = []

for employee in employees:

    if int(employee["salary"]) > 50000:
        high_earners.append(employee)

print(f"\nHigh earners: {len(high_earners)}")

with open("../output/high_earners.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=employees[0].keys()
    )

    writer.writeheader()
    writer.writerows(high_earners)

print(f"\nHigh earners: {len(high_earners)}")
print(f"\nhigh_earners.csv created successfully")

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)

    response.raise_for_status()

    users = response.json()

    for user in users[:3]:
        print(
            user["id"],
            "-",
            user["name"],
            "-",
            user["email"]
        )

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print(f"\n/users/9999 -> 404 Not found")

    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)


try:

    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    parsed_users = []

    for user in users:

        user_data = {

            "id": user.get("id"),

            "name": user.get("name"),

            "email": user.get("email"),

            "city": user.get("address", {}).get("city"),

            "company": user.get("company", {}).get("name")

        }

        parsed_users.append(user_data)



    with open("../output/users.json", "w", encoding="utf-8") as file:

        json.dump(parsed_users, file, indent=4)

    print(f"\nusers.json created successfully")


except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)
