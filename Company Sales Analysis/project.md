# Python NumPy Sales Analysis Assignment

This is a Python script for performing a basic analysis of company sales data from a `sales_data.txt` file. The script uses the NumPy library to efficiently load, clean, and analyze the numerical data.

---

## Features

- **Data Loading:** Loads regions, months, and numerical sales data from a comma-separated text file.
- **Data Cleaning:** Automatically finds and replaces missing sales values (`NaN`) with the average for that region.
- **Sales Analytics:**
    - Calculates the average sales for each region.
    - Determines the overall maximum and minimum sales values.
    - Identifies and displays "highlight" sales (defined as values > 300 or < 200).
- **Error Handling:** Gracefully handles cases where the input file is not found or contains formatting errors.

---

## Requirements

- Python 3.6+
- NumPy

To install the necessary library, run:
```bash
pip install numpy


*  How to run the Script
1. Make sure you have a data file named sales_data.txt in the same directory as the script.

2. Run the script from your terminal:
   python your_script_name.py