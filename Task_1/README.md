# Task 1: Python Core, OOP and Errors

## Project Description

This task demonstrates core Python concepts, object-oriented programming (OOP), exception handling, and CSV file handling.

The program reads employee information from `employees.csv` and performs different operations based on employee salaries and cities.

## Dataset

**File:** `data/employees.csv`

The dataset contains the following columns:

- `id` – Employee ID
- `name` – Employee name
- `department` – Employee department
- `salary` – Employee salary
- `city` – Employee city

## Concepts Implemented

### 1. Functions and Arguments
- Created a `bonus()` function.
- Used default arguments, `*args`, and `**kwargs`.
- Applied a maximum bonus limit using the `cap` option.

### 2. Object-Oriented Programming
- Created an `Employee` class with `name` and `salary`.
- Implemented the `annual_salary()` method.
- Created a `Manager` class inheriting from `Employee`.
- Used `super().__init__()` and method overriding with `get_details()`.

### 3. Exception Handling
- Created a custom exception named `InvalidSalaryError`.
- Raised an exception when an employee's salary is negative.
- Handled the exception using `try`, `except`, and `finally`.

### 4. List Comprehension and Functional Programming
- Used list comprehension to find employees earning above 50000.
- Used `map()` and `lambda` to calculate a 10% salary increase.
- Used `filter()` to select employees from Chennai.

### 5. Loops
- Used `continue` to skip employees with salary 0.
- Used `break` to stop the loop after finding the first salary above 85000.

### 6. CSV File Handling
- Used Python's built-in `csv` module.
- Used `csv.DictReader()` to read employee data.
- Converted salary values into integers for calculations.

## Project Structure

```text
task1_python_core/
│
├── data/
│   └── employees.csv
│
├── task1.py
│
└── README.md
```

## Technologies Used

- Python
- CSV Module

## How to Run

Open the terminal inside the `task1_python_core` folder and execute:

```bash
python task1.py
```

## Expected Output

```text
Above 50000: ['Rahul', 'Divya', 'Karthik', 'Meena', 'Suresh']

Chennai: ['Arun', 'Priya', 'Divya', 'Suresh']

Error: Invalid salary: -500
Transaction finished
```

## Conclusion

This task demonstrates Python functions, OOP concepts, inheritance, custom exceptions, list comprehension, `map()`, `filter()`, loops, and CSV file handling using Python's built-in CSV module.