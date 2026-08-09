import pandas as pd

# Load the dataset
df = pd.read_csv("data/students.csv")

print("===== DATASET INFORMATION =====")

# Number of rows and columns
print("Shape:", df.shape)

# Column names
print("\nColumns:")
print(df.columns.tolist())

# Data types
print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Basic statistics
print("\nBasic Statistics:")
print(df.describe())
# Visualization 1: Study Hours vs Marks

import matplotlib.pyplot as plt

plt.scatter(df["StudyHours"], df["Marks"])

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

# Calculate correlation FIRST
correlation = df["StudyHours"].corr(df["Marks"])

print("\nCorrelation between Study Hours and Marks:", round(correlation, 2))

# Create graph
plt.scatter(df["StudyHours"], df["Marks"])

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.show()
# Attendance vs Marks

attendance_correlation = df["Attendance"].corr(df["Marks"])

print("\nCorrelation between Attendance and Marks:",
      round(attendance_correlation, 2))

# Create graph
plt.scatter(df["Attendance"], df["Marks"])

plt.xlabel("Attendance (%)")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")

plt.show()

# Check for outliers in Marks

plt.boxplot(df["Marks"])

plt.ylabel("Marks")
plt.title("Marks Distribution and Outliers")

plt.show()
# Final EDA Report

average_marks = df["Marks"].mean()
average_study_hours = df["StudyHours"].mean()
average_attendance = df["Attendance"].mean()

print("\n========== EDA FINAL REPORT ==========")

print("Total Students:", len(df))
print("Average Marks:", round(average_marks, 2))
print("Average Study Hours:", round(average_study_hours, 2))
print("Average Attendance:", round(average_attendance, 2), "%")

print("\nStudy Hours vs Marks Correlation:",
      round(correlation, 2))

print("Attendance vs Marks Correlation:",
      round(attendance_correlation, 2))

print("\nMissing Values:")
print(df.isnull().sum().sum())
# EDA Findings

print("\n========== KEY FINDINGS ==========")

if correlation > 0.7:
    print("1. Study hours have a strong positive relationship with marks.")
elif correlation > 0.3:
    print("1. Study hours have a moderate positive relationship with marks.")
else:
    print("1. Study hours have a weak relationship with marks.")

if attendance_correlation > 0.7:
    print("2. Attendance has a strong positive relationship with marks.")
elif attendance_correlation > 0.3:
    print("2. Attendance has a moderate positive relationship with marks.")
else:
    print("2. Attendance has a weak relationship with marks.")

if df.isnull().sum().sum() == 0:
    print("3. No missing values were found in the dataset.")
else:
    print("3. Missing values were found and should be handled.")

print("4. Marks range from",
      df["Marks"].min(),
      "to",
      df["Marks"].max())

print("5. The dataset contains", len(df), "student records.")