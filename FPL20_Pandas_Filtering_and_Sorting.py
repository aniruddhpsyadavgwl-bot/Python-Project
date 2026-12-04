import pandas as pd

n = int(input())

students = []

for i in range(n):
    name, marks, attendance = input().split()

    students.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance)
    })

df = pd.DataFrame(students)

# Filter eligible students
eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

# Sort by marks descending and name alphabetically
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display result
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print("Total Eligible Students:", len(eligible))
