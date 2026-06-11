import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from scipy.stats import ttest_ind

# ==================================================
# CREATE FOLDERS
# ==================================================

os.makedirs("../reports", exist_ok=True)
os.makedirs("../visualizations", exist_ok=True)
os.makedirs("../presentation", exist_ok=True)

# ==================================================
# LOAD DATA
# ==================================================

df = pd.read_csv("../dataset/cleaned_superstore.csv")

print("Dataset Loaded Successfully")

# ==================================================
# BASIC CLEANING
# ==================================================

df.columns = df.columns.str.strip()

if "Order Date" in df.columns:
    df["Order Date"] = pd.to_datetime(df["Order Date"])

# ==================================================
# STATISTICAL SUMMARY
# ==================================================

summary = df.describe(include="all")
summary.to_csv("../reports/statistical_summary.csv")

print("Statistical Summary Generated")

# ==================================================
# BUSINESS STORY
# ==================================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

top_category = (
    df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)

top_region = (
    df.groupby("Region")["Sales"]
    .sum()
    .idxmax()
)

business_story = f"""
DATA STORYTELLING REPORT

Objective
---------
Analyze sales and profit performance to identify
business growth opportunities.

Key Findings
------------
1. Total Sales Generated : {total_sales:,.2f}

2. Total Profit Generated : {total_profit:,.2f}

3. Highest Revenue Category :
   {top_category}

4. Best Performing Region :
   {top_region}

Business Impact
---------------
The organization generates strong revenue from
its top-performing categories and regions.
Focusing marketing and inventory efforts on
these segments can improve profitability.

Recommendation
--------------
Increase investment in high-performing
categories and optimize discount strategies
to improve profit margins.
"""

with open("../reports/business_story.txt", "w") as f:
    f.write(business_story)

print("Business Story Generated")

# ==================================================
# HYPOTHESIS TESTING
# ==================================================

# H0:
# Discount has no impact on profit

# H1:
# Discount significantly affects profit

high_discount = df[df["Discount"] > 0.20]["Profit"]

low_discount = df[df["Discount"] <= 0.20]["Profit"]

t_stat, p_value = ttest_ind(
    high_discount,
    low_discount,
    equal_var=False
)

if p_value < 0.05:
    conclusion = (
        "Reject Null Hypothesis.\n"
        "Discount significantly affects Profit."
    )
else:
    conclusion = (
        "Fail to Reject Null Hypothesis.\n"
        "Discount does not significantly affect Profit."
    )

report = f"""
HYPOTHESIS TESTING REPORT

Null Hypothesis (H0)
--------------------
Discount has no significant impact on Profit.

Alternative Hypothesis (H1)
---------------------------
Discount significantly affects Profit.

Results
-------
T Statistic : {t_stat:.4f}

P Value : {p_value:.6f}

Conclusion
----------
{conclusion}
"""

with open(
    "../reports/hypothesis_testing_report.txt",
    "w"
) as f:
    f.write(report)

print("Hypothesis Testing Completed")

# ==================================================
# FINAL INSIGHTS
# ==================================================

insights = f"""
FINAL BUSINESS INSIGHTS

1. Total Sales:
{total_sales:,.2f}

2. Total Profit:
{total_profit:,.2f}

3. Top Category:
{top_category}

4. Top Region:
{top_region}

5. Statistical Validation:
P-Value = {p_value:.6f}

6. Recommendation:
Improve discount management and focus on
high-performing product categories.
"""

with open("../reports/final_insights.txt", "w") as f:
    f.write(insights)

print("Insights Generated")

# ==================================================
# VISUALIZATION 1
# SALES BY CATEGORY
# ==================================================

plt.figure(figsize=(8,5))

df.groupby("Category")["Sales"].sum().plot(
    kind="bar"
)

plt.title("Sales by Category")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig(
    "../visualizations/story_chart_1.png"
)

plt.close()

# ==================================================
# VISUALIZATION 2
# SALES BY REGION
# ==================================================

plt.figure(figsize=(8,5))

df.groupby("Region")["Sales"].sum().plot(
    kind="bar"
)

plt.title("Sales by Region")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig(
    "../visualizations/story_chart_2.png"
)

plt.close()

# ==================================================
# VISUALIZATION 3
# SALES VS PROFIT
# ==================================================

plt.figure(figsize=(8,5))

sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit"
)

plt.title("Sales vs Profit")

plt.tight_layout()

plt.savefig(
    "../visualizations/story_chart_3.png"
)

plt.close()

# ==================================================
# VISUALIZATION 4
# HYPOTHESIS CHART
# ==================================================

plt.figure(figsize=(8,5))

sns.boxplot(
    data=df,
    x=pd.cut(df["Discount"], bins=3),
    y="Profit"
)

plt.title("Discount vs Profit")

plt.tight_layout()

plt.savefig(
    "../visualizations/hypothesis_test_chart.png"
)

plt.close()

print("Visualizations Generated")

# ==================================================
# PRESENTATION CONTENT
# ==================================================

presentation = f"""
SLIDE 1
--------
Task 4
Data Storytelling & Statistical Validation

SLIDE 2
--------
Project Objective

Analyze business performance and validate
findings using statistical testing.

SLIDE 3
--------
Business Story

Total Sales:
{total_sales:,.2f}

Total Profit:
{total_profit:,.2f}

SLIDE 4
--------
Key Findings

Top Category:
{top_category}

Top Region:
{top_region}

SLIDE 5
--------
Hypothesis Testing

Null Hypothesis:
Discount has no impact on Profit.

Alternative Hypothesis:
Discount affects Profit.

P-Value:
{p_value:.6f}

SLIDE 6
--------
Conclusion

{conclusion}

SLIDE 7
--------
Recommendations

Focus on profitable categories.

Optimize discount strategy.

Improve regional performance.
"""

with open(
    "../presentation/presentation_content.txt",
    "w"
) as f:
    f.write(presentation)

print("Presentation Content Generated")

# ==================================================
# README
# ==================================================

readme = f"""
# Task 4 - Data Storytelling & Statistical Validation

## Dataset
cleaned_superstore.csv

## Objective

Transform analytical findings into
business insights and validate them
using statistical testing.

## Deliverables

- Business Story Report
- Hypothesis Testing Report
- Statistical Summary
- Final Insights Report
- Presentation Content
- Visualizations

## Statistical Test

Independent T-Test

## Key Result

P-Value = {p_value:.6f}

## Tools

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
"""

with open("../README.md", "w") as f:
    f.write(readme)

print("README Generated")

print("\nTASK 4 COMPLETED SUCCESSFULLY")