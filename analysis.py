import pandas as pd
import numpy as np

# Load student dataset
df = pd.read_csv("data/students.csv")

print("Student dataset loaded successfully!")

# Display first 5 students
print("\nFirst 5 student records:")
print(df.head())

# Display number of rows and columns
print("\nDataset shape:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Calculate average marks
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

# Calculate percentage
df["Percentage"] = (df["Average"] / 100) * 100

# Assign performance category
def calculate_performance(percentage):
    if percentage >= 90:
        return "Excellent"
    elif percentage >= 75:
        return "Good"
    elif percentage >= 60:
        return "Average"
    else:
        return "Needs Improvement"

df["Performance"] = df["Percentage"].apply(calculate_performance)

# Display student performance
print("\nStudent Performance Analysis:")
print(df[["Name", "Average", "Percentage", "Performance"]])

# Overall class average
class_average = df["Percentage"].mean()

print("\n========== CLASS ANALYSIS ==========")
print("Class Average:", round(class_average, 2), "%")

# Highest-performing student
topper = df.loc[df["Percentage"].idxmax()]

print("\nTop Performing Student:")
print("Name:", topper["Name"])
print("Percentage:", round(topper["Percentage"], 2), "%")

# Lowest-performing student
lowest = df.loc[df["Percentage"].idxmin()]

print("\nLowest Performing Student:")
print("Name:", lowest["Name"])
print("Percentage:", round(lowest["Percentage"], 2), "%")

# Subject-wise average
print("\nSubject-wise Average:")

print("Math:", round(df["Math"].mean(), 2))
print("Science:", round(df["Science"].mean(), 2))
print("English:", round(df["English"].mean(), 2))

import matplotlib.pyplot as plt

# Subject-wise average marks
subjects = ["Math", "Science", "English"]

averages = [
    df["Math"].mean(),
    df["Science"].mean(),
    df["English"].mean()
]

# Create bar chart
plt.figure(figsize=(8, 5))

plt.bar(subjects, averages)

plt.title("Subject-wise Average Performance")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 100)
plt.tight_layout()

# Save chart
plt.savefig("subject_performance.png")

# Display chart
plt.show()