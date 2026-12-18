# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV to JSON, XML and HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape

records = [
    {"ID": 1, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Diya", "Branch": "AIML", "Score": 92, "Status": "Pass"},
    {"ID": 3, "Name": "Kabir", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": 4, "Name": "Meera", "Branch": "ECE", "Score": 39, "Status": "Fail"},
    {"ID": 5, "Name": "Rohan", "Branch": "AIML", "Score": 81, "Status": "Pass"},
    {"ID": 6, "Name": "Anaya", "Branch": "ECE", "Score": 74, "Status": "Pass"},
    {"ID": 7, "Name": "Ishaan", "Branch": "CSE", "Score": 55, "Status": "Pass"},
    {"ID": 8, "Name": "Sara", "Branch": "AIML", "Score": 96, "Status": "Pass"},
    {"ID": 9, "Name": "Dev", "Branch": "ECE", "Score": 43, "Status": "Pass"},
    {"ID": 10, "Name": "Tara", "Branch": "CSE", "Score": 28, "Status": "Fail"}
]

with open("students.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", newline="", encoding="utf-8") as f:
    data = list(csv.DictReader(f))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

scores = [r["Score"] for r in data]
groups = {}
for row in data:
    groups.setdefault(row["Branch"], []).append(row["Score"])

print("Total records:", len(data))
print("Mean score:", round(statistics.mean(scores), 2))
print("Minimum score:", min(scores), "Maximum score:", max(scores))
print("Count per branch:", {branch: len(values) for branch, values in groups.items()})

filtered = [r for r in data if r["Score"] >= 40]
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(filtered, f, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in filtered
)
html = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #999;padding:8px;text-align:left}th{background:#e6e6e6}</style>
</head><body><h1>Student Performance Report</h1>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + html_rows + "</table></body></html>"

with open("students.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Exported filtered records to students.json, students.xml and students.html")
