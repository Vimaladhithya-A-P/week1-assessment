# Week 1 – Python & Data Engineering Assessment

## Overview

This repository contains the practical assignments completed as part of the Week 1 Python and Data Engineering training. The assessment focuses on Python programming, data processing, API integration, data analysis, visualization, and version control.

## Tasks Completed

### Task 1 – Python Core, OOP and Exception Handling
- Implemented functions using default arguments, `*args`, and `**kwargs`.
- Practiced lambda functions, map, filter, and list comprehensions.
- Created classes using inheritance and method overriding.
- Implemented custom exceptions and handled errors using try, except, and finally.
- Practiced loops using break and continue.

### Task 2 – File Handling, APIs and Environment Variables
- Created and managed a Python virtual environment.
- Read and wrote CSV and JSON files.
- Used `requests` to fetch data from a REST API.
- Handled API timeouts, connection errors, and HTTP status codes.
- Used `python-dotenv` to load environment variables.
- Managed project dependencies using requirements.txt.

### Task 3 – NumPy, Pandas and Matplotlib
- Created NumPy arrays and performed mathematical operations, broadcasting, and matrix multiplication.
- Loaded and explored employee data using Pandas.
- Performed data cleaning by handling missing values, removing duplicates, and correcting data types.
- Used filtering, `groupby()`, aggregation, and different types of joins.
- Created bar, histogram, scatter, and line charts using Matplotlib.
- Saved visualizations as PNG files and documented insights.

### Task 4 – Git, Terminal and Jupyter Notebook
- Created and managed a GitHub repository.
- Worked with feature branches and performed Git commits.
- Practiced terminal commands such as `mkdir`, `mv`, `cp`, and `grep`.
- Created and executed Jupyter Notebooks with Markdown headings and `%timeit`.
- Exported notebooks into Python scripts using nbconvert.
- Created a Pull Request, merged changes into the main branch, and resolved a README merge conflict.

## Setup Instructions

**1. Clone the repository**

```bash
git clone <repository-url>
```

**2. Navigate to the project directory**

```bash
cd week1-assessment
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install the required packages**

```bash
pip install -r requirements.txt
```

**6. Run the Python scripts**

```bash
python filename.py
```

For Jupyter Notebook:

```bash
jupyter notebook
```

## Key Findings

- Identified five employees earning above ₹50,000.
- Found Chennai to be the city with the highest number of employees in the provided dataset.
- Calculated department-wise employee headcount, average salary, and maximum salary.
- Identified departments without employees using an outer join.
- Cleaned employee data by handling missing salaries and duplicate records.
- Created visualizations to understand salary distributions and relationships between employee attributes.

## Technologies and Tools Used

- **Programming:** Python
- **Data Analysis:** NumPy, Pandas
- **Visualization:** Matplotlib
- **API Integration:** Requests, JSON
- **Environment Management:** Virtual Environment, python-dotenv
- **Development Tools:** VS Code, Jupyter Notebook
- **Version Control:** Git and GitHub

## Conclusion

This assessment provided practical experience in Python programming and data engineering fundamentals. It helped strengthen skills in writing reusable code, handling files, integrating REST APIs, cleaning and analysing datasets, creating visualizations, and managing code using Git and GitHub.