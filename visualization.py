import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Student": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
    "Marks": [75, 88, 92, 65, 80, 78, 95, 70, 85, 90],
    "Hours_Studied": [3, 5, 6, 2, 4, 3.5, 7, 2.5, 5.5, 6.5]
}

df = pd.DataFrame(data)

print(df)

plt.figure(figsize=(6,4))
plt.scatter(df["Hours_Studied"], df["Marks"], color="blue")
plt.title("Scatter Plot")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

plt.figure(figsize=(6,4))
plt.plot(df["Student"], df["Marks"], marker='o', color="green")
plt.title("Line Chart")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

plt.figure(figsize=(6,4))
plt.bar(df["Student"], df["Marks"], color="orange")
plt.title("Bar Chart")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()

plt.figure(figsize=(6,4))
sns.scatterplot(x="Hours_Studied", y="Marks", data=df, color="red", s=100)
plt.title("Scatter Plot using Seaborn")
plt.show()

plt.figure(figsize=(6,4))
sns.lineplot(x="Student", y="Marks", data=df, marker="o")
plt.title("Line Chart using Seaborn")
plt.show()

plt.figure(figsize=(6,4))
sns.barplot(x="Student", y="Marks", data=df)
plt.title("Bar Chart using Seaborn")
plt.show()