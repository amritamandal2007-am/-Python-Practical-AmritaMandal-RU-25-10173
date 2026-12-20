# Multi-Chart Student Performance Report
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create student DataFrame
data = {
    "Name": [
        "Rahul", "Priya", "Amit", "Neha", "Rohan",
        "Anjali", "Karan", "Sneha", "Arjun", "Pooja",
        "Vikas", "Riya", "Manish", "Simran", "Aakash",
        "Divya", "Mohit", "Kavya", "Sahil", "Nisha",
        "Varun", "Isha", "Ravi", "Meena", "Aryan"
    ],
    "Python": [85, 92, 65, 78, 45, 95, 55, 88, 72, 60,
               81, 76, 69, 90, 58, 84, 73, 96, 67, 79,
               87, 62, 91, 74, 83],
    "Java": [80, 88, 70, 75, 40, 93, 58, 85, 68, 65,
             79, 82, 72, 91, 55, 86, 77, 94, 63, 80,
             89, 60, 92, 71, 84],
    "Maths": [90, 85, 60, 82, 50, 98, 62, 90, 75, 55,
              84, 78, 65, 88, 61, 89, 70, 95, 68, 81,
              86, 64, 93, 76, 87],
    "English": [75, 90, 68, 80, 42, 94, 60, 86, 70, 58,
                82, 75, 71, 89, 57, 83, 76, 92, 65, 78,
                85, 63, 90, 73, 80],
    "Science": [88, 91, 63, 77, 48, 96, 57, 89, 74, 62,
                85, 79, 67, 93, 59, 87, 72, 97, 69, 82,
                90, 66, 94, 75, 86]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "English", "Science"]

# 2. Calculate subject averages
averages = df[subjects].mean()

# 3. Calculate total marks and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# 4. Assign grades
def calculate_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("STUDENT MARKS DATA")
print(df.to_string(index=False))

print("\nSUBJECT AVERAGES")
print(averages)

print("\nGRADE DISTRIBUTION")
print(df["Grade"].value_counts().sort_index())

# 5. Bar Chart - Subject Averages
plt.figure(figsize=(9, 5))

bars = plt.bar(
    subjects,
    averages,
    color=["skyblue", "orange", "lightgreen", "salmon", "violet"],
    edgecolor="black",
    label="Average Marks"
)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        f"{bar.get_height():.2f}",
        ha="center"
    )

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.show()

# 6. Pie Chart - Grade Distribution
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

explode = [0.1 if x == grade_counts.max() else 0
           for x in grade_counts]

plt.figure(figsize=(7, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# 7. Histogram - Overall Percentage
plt.figure(figsize=(9, 5))

plt.hist(
    df["Percentage"],
    bins=8,
    color="lightgreen",
    edgecolor="black",
    label="Students"
)

plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

print("\nAll three charts saved successfully!")
