# -------------------------------
# PyDataToolkit - Simple Version
# -------------------------------
# Author: ChatGPT (for your project)
# Description: Lightweight data analysis toolkit using only built-in Python tools + matplotlib

import csv
import statistics
import matplotlib.pyplot as plt

# -------------------------------
# 1. Data Loading
# -------------------------------
def read_csv(filepath):
    data = []
    with open(filepath, "r", newline='', encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

# -------------------------------
# 2. Data Cleaning
# -------------------------------
def drop_missing(data, column):
    """Remove rows where the given column is empty"""
    return [row for row in data if row[column] != ""]

def fill_missing(data, column, value):
    """Fill missing values in a given column"""
    for row in data:
        if row[column] == "":
            row[column] = value
    return data

# -------------------------------
# 3. Data Transformation
# -------------------------------
def select_columns(data, columns):
    """Return subset of data with selected columns"""
    return [{col: row[col] for col in columns} for row in data]

def filter_rows(data, condition_func):
    """Return rows that match the condition"""
    return [row for row in data if condition_func(row)]

def sort_by(data, column, reverse=False):
    """Sort data by column"""
    return sorted(data, key=lambda x: float(x[column]) if x[column].replace('.','',1).isdigit() else x[column], reverse=reverse)

# -------------------------------
# 4. Statistical Analysis
# -------------------------------
def column_values(data, column):
    """Extract numeric values from a column"""
    vals = []
    for row in data:
        try:
            vals.append(float(row[column]))
        except:
            continue
    return vals

def mean(data, column):
    vals = column_values(data, column)
    return round(statistics.mean(vals), 2) if vals else None

def median(data, column):
    vals = column_values(data, column)
    return round(statistics.median(vals), 2) if vals else None

def mode(data, column):
    vals = column_values(data, column)
    try:
        return statistics.mode(vals)
    except:
        return None

def variance(data, column):
    vals = column_values(data, column)
    return round(statistics.variance(vals), 2) if len(vals) > 1 else None

def correlation(data, col1, col2):
    vals1 = column_values(data, col1)
    vals2 = column_values(data, col2)
    if len(vals1) == len(vals2) and len(vals1) > 1:
        return round(statistics.correlation(vals1, vals2), 2)
    return None

# -------------------------------
# 5. Data Visualization
# -------------------------------
def plot_histogram(data, column):
    vals = column_values(data, column)
    plt.hist(vals, bins=10)
    plt.title(f"Histogram of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.show()

def plot_bar_chart(data, column):
    vals = column_values(data, column)
    plt.bar(range(len(vals)), vals)
    plt.title(f"Bar Chart of {column}")
    plt.xlabel("Index")
    plt.ylabel(column)
    plt.show()

# -------------------------------
# 6. Summary Report
# -------------------------------
def data_summary(data):
    print("\n--- DATA SUMMARY REPORT ---")
    print(f"Total Rows: {len(data)}")
    if not data:
        return
    columns = data[0].keys()
    for col in columns:
        total = len(data)
        empty = sum(1 for row in data if row[col] == "")
        print(f"{col}: Non-empty = {total - empty}, Empty = {empty}")

# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    # Example: Load dataset
    file_path = "data.csv"  # put your CSV file name here
    data = read_csv(file_path)

    # Clean data
    data = drop_missing(data, "Age")

    # Analyze
    print("Mean Age:", mean(data, "Age"))
    print("Median Age:", median(data, "Age"))

    # Visualize
    plot_histogram(data, "Age")

    # Summary
    data_summary(data)
