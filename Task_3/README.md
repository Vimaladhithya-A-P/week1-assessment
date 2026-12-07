# Task 3: NumPy, Pandas and Matplotlib

## Project Description

This task demonstrates NumPy array operations, data manipulation using Pandas, data cleaning, grouping, merging, and data visualization using Matplotlib.

The program works with employee and department datasets to perform numerical calculations, analyze employee information, clean missing and duplicate data, and generate different charts.

## Dataset

**Files:**
- `data/input/employees.csv`
- `data/input/departments.csv`

The `employees.csv` dataset contains the following columns:

- `id` – Employee ID
- `name` – Employee name
- `department` – Employee department
- `salary` – Employee salary
- `city` – Employee city

The `departments.csv` dataset contains the following columns:

- `department` – Department name
- `head` – Department head
- `budget` – Department budget

## Concepts Implemented

### 1. NumPy Array Operations
- Created a NumPy array containing marks of 4 students across 3 subjects.
- Used `shape` to display the dimensions of the array.
- Calculated student averages using `axis=1`.
- Calculated subject averages using `axis=0`.
- Added 5 grace marks using broadcasting.
- Calculated weighted scores using `np.dot()`.

### 2. Pandas Data Analysis
- Loaded employee data using `pd.read_csv()`.
- Used `info()` to display dataset information.
- Used `describe()` to generate statistical summaries.
- Used `loc[]` and `iloc[]` to access specific rows and columns.
- Applied filtering conditions to select employees based on salary and other details.

### 3. Data Cleaning
- Created employee data containing 2 missing salary values and 1 duplicate row.
- Identified missing values using `isnull().sum()`.
- Replaced missing salary values with the median salary using `fillna()`.
- Removed duplicate rows using `drop_duplicates()`.
- Corrected column data types using `astype()`.
- Saved the cleaned employee data to `cleaned_employees.csv`.

### 4. GroupBy and Merge Operations
- Used `groupby()` and `agg()` to calculate department-wise headcount, average salary, and maximum salary.
- Used `pd.merge()` to perform inner, left, and outer joins between employee and department datasets.
- Identified departments that have no employees using a left merge.

### 5. Data Visualization
Created four different charts using Matplotlib:

- **Bar Chart** – Displays average salary by department.
- **Histogram** – Shows the distribution of employee salaries.
- **Scatter Plot** – Displays the relationship between employee ID and salary.
- **Line Chart** – Shows employee salary trends based on employee ID.

Saved all charts as PNG files in the `charts/` folder.

## Project Structure

```text
Task_3/
│
├── data/
│   ├── input/
│   │   ├── employees.csv
│   │   └── departments.csv
│   │
│   └── processed/
│       └── cleaned_employees.csv
│
├── charts/
│   ├── bar_chart.png
│   ├── histogram.png
│   ├── scatter_chart.png
│   └── line_chart.png
│
├── notebook/
│   └── Task_3.ipynb
│
├── requirements.txt
│
└── README.md
```

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Jupyter Notebook

## How to Run

Open the terminal inside the `Task_3` folder.

Install the required packages using:

```bash
pip install -r requirements.txt
```

Open the `Task_3` folder in VS Code.

Open the `notebook/Task_3.ipynb` file and execute all cells.

The cleaned employee dataset will be saved in `data/processed/`, and the generated charts will be saved in the `charts/` folder.

## Expected Output

- NumPy array shape: `(4, 3)`.
- Student averages and subject averages.
- Marks after adding 5 grace marks.
- Weighted scores calculated using `np.dot()`.
- Employee dataset information and statistical summary.
- Cleaned employee dataset with 8 unique records and no missing salary values.
- Department-wise headcount, average salary, and maximum salary.
- Inner, left, and outer merge results.
- Marketing identified as the department with no employees.
- Four charts saved as PNG files.

## Conclusion

This task demonstrates NumPy array operations, Pandas data analysis, data cleaning, grouping, merging, and data visualization using Matplotlib. It provides practical experience in processing employee datasets and presenting useful information through charts.