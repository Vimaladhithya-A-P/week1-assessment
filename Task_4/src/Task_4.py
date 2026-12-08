"""
Task - 4
Git, Terminal and Notebook
Requirements
• Create a repository week1-assessment, work on feature/analysis and commit in at
least 5 small steps with clear messages
• Use the terminal to create the folder structure data/, notebooks/, reports/, src/ (use
mkdir, mv, cp) and use grep to find 'Chennai' in the data file
• Put the analysis in a Jupyter notebook with markdown headings and use %timeit once;
export it to .py with nbconvert
• Open a Pull Request, merge it into main and resolve one deliberate conflict in README.md
• Write a README with setup steps and a 5-line summary of findings
"""

#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis
# 
# ## Introduction
# This notebook analyzes employee data using Pandas.
# 
# ## Objectives
# - Explore employee records.
# - Calculate salary statistics.
# - Analyze department-wise salaries.
# - Analyze city-wise employee counts.
# - Identify high-salary employees.
# - Measure execution time using %timeit.

# In[1]:


import pandas as pd


# In[2]:


df = pd.read_csv("../data/employees.csv")

print(df)


# In[9]:


print(f"First 5 rows of the dataset:\n{df.head()}\n")

df.info()

print(f"\nStatistical summary:\n{df.describe()}")


# In[4]:


average_salary = df["salary"].mean()
maximum_salary = df["salary"].max()
minimum_salary = df["salary"].min()

print(f"Average salary: {average_salary}")
print(f"Maximum salary: {maximum_salary}")
print(f"Minimum salary: {minimum_salary}")


# In[5]:


department_salary = df.groupby("department")["salary"].mean()

print("Department-wise average salary:")
print(department_salary)


# In[6]:


city_count = df["city"].value_counts()

print("City-wise employee count:")
print(city_count)


# In[7]:


high_salary = df[df["salary"] > 50000]

print("Employees earning more than 50000:")
print(high_salary)


# In[8]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# In[ ]:




