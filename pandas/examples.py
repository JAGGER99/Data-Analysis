import pandas as pd


print("PANDAS EXAMPLES")

students = pd.DataFrame(
    {
        "name": ["Ana", "Ben", "Cara", "Dion"],
        "score": [88, 92, 79, 95],
        "hours_studied": [6, 8, 4, 9],
        "group": ["A", "A", "B", "B"],
    }
)

print("\nStudents DataFrame:")
print(students)

print("\nSummary statistics:")
print(students.describe(numeric_only=True))

students["passed"] = students["score"] >= 80
students["effort_level"] = students["hours_studied"].apply(
    lambda hours: "high" if hours >= 7 else "standard"
)

print("\nWith new columns:")
print(students)

high_scores = students[students["score"] >= 90]
print("\nStudents with scores >= 90:")
print(high_scores)

group_summary = students.groupby("group").agg(
    average_score=("score", "mean"),
    total_hours=("hours_studied", "sum"),
)
print("\nGroup summary:")
print(group_summary)

attendance = pd.DataFrame(
    {
        "name": ["Ana", "Ben", "Cara", "Dion"],
        "attendance_rate": [0.98, 0.91, 0.88, 0.99],
    }
)

merged = students.merge(attendance, on="name", how="left")
print("\nMerged DataFrame:")
print(merged)
