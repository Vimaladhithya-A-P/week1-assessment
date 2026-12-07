# Task 2: Files, APIs and Environment

## Project Description

This task demonstrates Python file handling, CSV and JSON operations, REST API requests, environment variable management, and exception handling.

The program reads employee information from `employees.csv`, converts the data into JSON, filters high-earning employees, and fetches user details from an external API.

## Dataset

**File:** `data/input/employees.csv`

The dataset contains employee information used for CSV reading, JSON conversion, and salary filtering.

## Concepts Implemented

### 1. Virtual Environment and Dependencies
- Created a Python virtual environment using `venv`.
- Created `requirements.txt` to manage project dependencies.
- Installed required packages using `pip install -r requirements.txt`.

### 2. CSV File Handling
- Used Python's built-in `csv` module.
- Used `csv.DictReader()` to read employee records.
- Counted the total number of employee records.
- Filtered employees earning above 50000.
- Saved all employee records into `employees.json`.
- Saved high-earning employees into `high_earners.csv`.

### 3. Environment Variables
- Created a `.env` file to store the API key.
- Loaded environment variables using `python-dotenv`.
- Used `os.getenv()` to access the API key.
- Added `.env` and `venv/` to `.gitignore`.

### 4. REST API Requests
- Used the `requests` library to send GET requests.
- Fetched user details from JSONPlaceholder API.
- Set a timeout of 5 seconds.
- Printed the ID, name, and email of the first three users.

### 5. Exception Handling and Status Codes
- Handled `Timeout` exceptions.
- Handled `ConnectionError` exceptions.
- Checked the 404 response using `/users/9999`.
- Used `raise_for_status()` to handle HTTP errors.

### 6. JSON Parsing
- Parsed nested JSON fields using `.get()`.
- Extracted the required user information.
- Saved the extracted data into `users.json`.

## Project Structure

```text
Task_2/
│
├── data/
│   └── input/
│       └── employees.csv
│
├── output/
│   ├── employees.json
│   ├── high_earners.csv
│   └── users.json
│
├── src/
│   └── Task_2.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Technologies Used

- Python
- CSV Module
- JSON Module
- Requests
- Python-dotenv
- Virtual Environment (venv)

## How to Run

**1. Create a virtual environment**

```bash
python -m venv venv
```

**2. Activate the environment (Windows)**

```bash
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the program**

```bash
python src/Task_2.py
```

## Expected Output

```text
Rows read: 8 | High earners: 5

1 - Leanne Graham - Sincere@april.biz

/users/9999 -> 404 Not found
```

## Conclusion

This task demonstrates CSV and JSON file handling, REST API integration, environment variable management, virtual environment setup, and exception handling using Python.