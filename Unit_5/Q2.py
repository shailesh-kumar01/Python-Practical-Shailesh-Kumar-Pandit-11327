# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student_{i:02d}" for i in range(1, 21)],
    "Math": [78, 88, 56, 91, 67, 72, 84, 49, 95, 61, 73, 82, 58, 69, 77, 86, 44, 93, 65, 80],
    "Python": [85, 92, 61, 89, 70, 75, 88, 52, 97, 64, 79, 85, 60, 72, 81, 90, 48, 95, 68, 83],
    "Statistics": [74, 86, 59, 93, 65, 70, 82, 45, 91, 63, 76, 80, 55, 68, 79, 84, 42, 94, 62, 78],
    "English": [80, 84, 65, 87, 72, 78, 85, 58, 90, 67, 74, 88, 62, 70, 82, 86, 53, 92, 69, 81],
    "AI": [82, 90, 63, 95, 69, 74, 87, 51, 96, 66, 78, 89, 57, 73, 80, 92, 46, 98, 64, 85]
}
df = pd.DataFrame(data)
subjects = ["Math", "Python", "Statistics", "English", "AI"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("Subject averages:\n", averages)
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]])
print("\nGrade distribution:\n", grade_counts)

plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

plt.figure(figsize=(7, 7))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.08 if i == grade_counts.values.argmax() else 0 for i in range(5)])
plt.title("Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

plt.figure(figsize=(9, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Student percentages")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_performance.csv", index=False)
print("\nSaved three PNG charts and student_performance.csv")
