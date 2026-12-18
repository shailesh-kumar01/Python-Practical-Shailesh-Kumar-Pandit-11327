# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))
if n <= 0:
    raise ValueError("Number of students must be positive.")

for i in range(n):
    print(f"\nStudent {i+1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j+1} (0-100): ")) for j in range(4))
    if any(m < 0 or m > 100 for m in marks):
        raise ValueError("Marks must be between 0 and 100.")
    students.append((roll, name, marks))

def grade(percent):
    if percent >= 90: return "A"
    if percent >= 75: return "B"
    if percent >= 60: return "C"
    if percent >= 40: return "D"
    return "F"

results = []
subject_totals = [0.0] * 4
for roll, name, (m1, m2, m3, m4) in students:
    marks = (m1, m2, m3, m4)
    total = sum(marks)
    percent = total / 4
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    results.append((roll, name, total, percent, grade(percent), marks))

print("\n--- STUDENT GRADEBOOK ---")
for roll, name, total, percent, letter, marks in results:
    print(f"{roll:10} {name:20} Total={total:6.1f} Percentage={percent:5.1f}% Grade={letter}")

topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])
print("\nClass topper:", topper[1], f"({topper[3]:.1f}%)")
print("Lowest scorer:", lowest[1], f"({lowest[3]:.1f}%)")
print("Subject-wise averages:", [round(x/n, 2) for x in subject_totals])
print("Students passing all subjects:", sum(all(m >= 40 for m in r[5]) for r in results))
ranked = tuple(r[1] for r in sorted(results, key=lambda x: x[3], reverse=True))
print("Ranked tuple of names:", ranked)
