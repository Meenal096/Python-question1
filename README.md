ANSWER 1:

# FPL19 – NumPy Array Analyzer

## Objective
Write a Python program using NumPy to analyze an array of integers.

## Requirements
- Display maximum and minimum values.
- Calculate the mean with exactly two decimal places.
- Display elements at indices 1, 3, 5, ... using slicing.
- Add 5 to every element using vectorization.

## Python Program
The complete program is provided in `FPL19_NumPy_Array_Analyzer.py`.

## Sample Test Case 1 – Positive Numbers

**Input**
```text
5
10 20 30 40 50
```

**Output**
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
```

## Sample Test Case 2 – Negative Number and Zero

**Input**
```text
4
-5 0 5 10
```

**Output**
```text
Maximum: 10
Minimum: -5
Mean: 2.50
Elements at indices 1, 3, 5, ...: [ 0 10]
Array after adding 5: [ 0  5 10 15]
```

## Sample Test Case 3 – Mixed Numbers

**Input**
```text
6
-10 -5 0 5 10 15
```

**Output**
```text
Maximum: 15
Minimum: -10
Mean: 2.50
Elements at indices 1, 3, 5, ...: [-5  5 15]
Array after adding 5: [-5  0  5 10 15 20]
```

## Conclusion
The program successfully performs NumPy array operations, calculates statistical values, uses slicing, and applies vectorized addition.

QUESTION 2:
# Pandas Filtering and Sorting

## Aim
To create a Python program using Pandas to filter and sort student records based on marks and attendance percentage.

## Problem Statement
Write a Python program that reads student records containing name, marks, and attendance percentage and stores them in a Pandas DataFrame.

A student is eligible if:
- Marks are at least 60.
- Attendance is at least 75%.

The program filters eligible students, sorts them by marks in descending order, and sorts names alphabetically when marks are equal.

## Requirements
- Python 3
- Pandas library

## Program File
`q2.py`

## How the Program Works
1. Reads the number of students.
2. Accepts student names, marks, and attendance.
3. Creates a Pandas DataFrame.
4. Filters students who satisfy both eligibility conditions.
5. Sorts eligible students by marks in descending order.
6. Sorts students alphabetically when marks are equal.
7. Displays eligible records and total eligible count.
8. Displays "No Eligible Students" if nobody qualifies.

## Sample Input/Output

### Sample 1: Eligible Students

**Input:**
```text
4
Aman 85 90
Riya 70 80
Karan 55 90
Neha 90 95
```

**Output:**
```text
Name  Marks  Attendance
Neha     90          95
Aman     85          90
Riya     70          80
Total Eligible Students: 3
```

### Sample 2: No Eligible Students

**Input:**
```text
3
Aman 50 90
Riya 80 60
Karan 55 70
```

**Output:**
```text
No Eligible Students
Total Eligible Students: 0
```

### Sample 3: Equal Marks

**Input:**
```text
4
Riya 80 90
Aman 80 85
Neha 90 95
Karan 80 80
```

**Output:**
```text
Name  Marks  Attendance
Neha     90          95
Aman     80          85
Karan    80          80
Riya     80          90
Total Eligible Students: 4
```

## How to Run
Install Pandas:

```bash
pip install pandas
```

Run the program:

```bash
python q2.py
```

## Conclusion
The program successfully uses Pandas DataFrame operations to filter eligible students, sort records, and display the total number of eligible students.

QUESTION 3:
# Sales Visualization using Matplotlib and Seaborn

## Aim
To create a Python program that analyzes sales data and visualizes it using Matplotlib and Seaborn.

## Problem Statement
Write a Python program that accepts sales records containing labels and sales values, stores the data in a Pandas DataFrame, and generates visualizations.

The program performs the following operations:
- Calculates total sales.
- Identifies the label with the highest sales.
- Creates a line chart using Matplotlib.
- Creates a bar chart using Seaborn.
- Saves both charts as PNG files.
- Displays sales values with exactly two decimal places.
- If multiple labels have the same highest sales, selects the first one entered.

## Requirements
- Python 3
- Pandas
- Matplotlib
- Seaborn

## Files Included
- `q3.py` - Main Python program.
- `sales_line.png` - Matplotlib line chart.
- `sales_bar.png` - Seaborn bar chart.

## How the Program Works
1. Reads the number of sales records.
2. Accepts labels and their corresponding sales values.
3. Creates a Pandas DataFrame.
4. Calculates the total sales.
5. Finds the highest sales value and its label.
6. Generates and saves a line chart.
7. Generates and saves a bar chart.
8. Displays the results with two decimal places.

## Sample Input/Output

### Sample 1: Equal Highest Sales

**Input:**
```text
4
North 120.50
South 200.75
East 200.75
West 80.00
```

**Output:**
```text
Total Sales: 602.00
Highest Sales Label: South
Highest Sales Value: 200.75
```

### Sample 2: Different Sales Values

**Input:**
```text
3
Jan 0
Feb 150
Mar 75
```

**Output:**
```text
Total Sales: 225.00
Highest Sales Label: Feb
Highest Sales Value: 150.00
```

### Sample 3: Two Sales Records

**Input:**
```text
2
A 10
B 25.50
```

**Output:**
```text
Total Sales: 35.50
Highest Sales Label: B
Highest Sales Value: 25.50
```

## Installation

Install the required libraries:

```bash
pip install pandas matplotlib seaborn
```

## How to Run

```bash
python q3.py
```

## Output Charts

### Sales Line Chart
Generated using Matplotlib and saved as `sales_line.png`.

### Sales Bar Chart
Generated using Seaborn and saved as `sales_bar.png`.

## Conclusion
The program successfully analyzes sales records, calculates total sales, identifies the highest-selling label, and generates line and bar chart visualizations using Python libraries.
