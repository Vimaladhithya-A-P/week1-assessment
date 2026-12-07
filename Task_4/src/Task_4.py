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




