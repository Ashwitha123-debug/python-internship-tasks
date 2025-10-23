import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data=pd.read_csv("students.csv")
print("datasetpreview")
print(data.head())

# Calculate the average of a selected column (Marks)
average_marks = data['Marks'].mean()
print(f"\nAverage Marks: {average_marks:.2f}")

# Find maximum and minimum marks
max_marks = data['Marks'].max()
min_marks = data['Marks'].min()
print(f"Highest Marks: {max_marks}")
print(f"Lowest Marks: {min_marks}")

# Get basic statistical summary
print("\nSummary statistics:")
print(data.describe())

# Step 3: Visualizations – Add this block after analysis
# 1️⃣ Bar chart – Marks of each student
plt.figure(figsize=(8, 5))
plt.bar(data['Name'], data['Marks'], color='skyblue')
plt.title('Marks of Students')
plt.xlabel('Name')
plt.ylabel('Marks')
plt.show()

# 2️⃣ Scatter plot – Hours studied vs Marks
plt.figure(figsize=(8, 5))
plt.scatter(data['Hours_Studied'], data['Marks'], color='orange')
plt.title('Hours Studied vs Marks')
plt.xlabel('Hours Studied')
plt.ylabel('Marks')
plt.show()

# 3️⃣ Heatmap – correlation between numeric columns
plt.figure(figsize=(6, 4))
sns.heatmap(data.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()
print("\nInsights & Observations:")
print("1. Students who studied more hours generally scored higher marks.")
print("2. The correlation heatmap shows a strong positive relationship between 'Hours_Studied' and 'Marks'.")
print("3. Average marks of the class is around 79, showing decent overall performance.")
