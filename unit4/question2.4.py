# Structured Data ETL Pipeline (CSV → JSON & XML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean

# 1. Create CSV file
records = [
    [101, "Rahul", "CSE", 85, "Pass"],
    [102, "Priya", "ECE", 92, "Pass"],
    [103, "Amit", "CSE", 65, "Pass"],
    [104, "Neha", "IT", 78, "Pass"],
    [105, "Rohan", "ECE", 45, "Fail"],
    [106, "Anjali", "CSE", 95, "Pass"],
    [107, "Karan", "IT", 55, "Fail"],
    [108, "Sneha", "ECE", 88, "Pass"],
    [109, "Arjun", "IT", 72, "Pass"],
    [110, "Pooja", "CSE", 60, "Pass"]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(records)

# 2. Read CSV file
data = []

with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        data.append(row)

# 3. Calculate summary statistics
scores = [row["Score"] for row in data]

groups = defaultdict(list)

for row in data:
    groups[row["Branch"]].append(row["Score"])

print("Total Records:", len(data))
print("Mean Score:", mean(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

print("\nBranch-wise Count:")
for branch, values in groups.items():
    print(branch, ":", len(values))

# 4. Filter records with score >= 70
filtered = [row for row in data if row["Score"] >= 70]

# 5. Export to JSON
with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)

# 6. Export to XML
root = ET.Element("Students")

for row in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# 7. Export to HTML
with open("students.html", "w") as f:
    f.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
        body {
            font-family: Arial;
            background-color: #f2f2f2;
            padding: 20px;
        }
        h2 {
            text-align: center;
            color: darkblue;
        }
        table {
            width: 80%;
            margin: auto;
            border-collapse: collapse;
            background: white;
        }
        th {
            background-color: navy;
            color: white;
        }
        th, td {
            border: 1px solid black;
            padding: 10px;
            text-align: center;
        }
        tr:nth-child(even) {
            background-color: #dddddd;
        }
    </style>
    </head>
    <body>
    <h2>Student Score Report</h2>
    <table>
    <tr>
        <th>ID</th>
        <th>Name</th>
        <th>Branch</th>
        <th>Score</th>
        <th>Status</th>
    </tr>
    """)

    for row in filtered:
        f.write("<tr>")
        for key in ["ID", "Name", "Branch", "Score", "Status"]:
            f.write("<td>" + str(row[key]) + "</td>")
        f.write("</tr>")

    f.write("</table></body></html>")

print("\nFiltered Records:", len(filtered))
print("CSV, JSON, XML and HTML files created successfully!")

