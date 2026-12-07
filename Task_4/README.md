# Task 4: Git, Terminal and Jupyter Notebook

## Project Description

This task demonstrates Git version control, terminal commands, Jupyter Notebook, and Python data analysis.

The employee dataset is analyzed using Pandas to calculate salary statistics and explore employee information.

## Folder Structure

```text
Task_4/
│
├── data/
│   └── employees.csv
│
├── notebooks/
│   └── Task_4.ipynb
│
├── reports/
│
├── src/
│   └── Task_4.py
│
└── README.md
```

## Technologies Used

- Python
- Pandas
- Jupyter Notebook
- Git
- GitHub

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project folder

```bash
cd week1-assessment/Task_4
```

### 3. Install required packages

```bash
pip install pandas jupyter nbconvert
```

### 4. Open Jupyter Notebook

```bash
jupyter notebook
```

Open `notebooks/Task_4.ipynb` and execute all cells.

### 5. Export Notebook to Python

```bash
jupyter nbconvert --to script notebooks/Task_4.ipynb --output-dir=src
```

The exported Python file will be available inside the `src/` folder.

## Terminal Commands Demonstrated

| Command | Purpose |
|---|---|
| mkdir | Create directories |
| mv | Move files |
| cp | Copy files |
| grep | Search for Chennai in the CSV file |

## Summary of Findings

1. Employee information was successfully loaded from the CSV dataset.
2. Average, maximum, and minimum employee salaries were calculated.
3. Department-wise average salaries were analyzed.
4. City-wise employee counts were identified.
5. Employees earning more than 50,000 were filtered successfully.

## Performance Analysis

The `%timeit` magic command was used in Jupyter Notebook to measure the execution time of calculating average employee salary.

## Git Operations

- Created a feature branch named `feature/analysis`.
- Made at least five small commits with meaningful messages.
- Created a Pull Request on GitHub.
- Resolved a deliberate conflict in `README.md`.
- Merged the Pull Request into the `main` branch.

