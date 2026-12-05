import pandas as pd

n = int(input())
records = []

for i in range(n):
    name, marks, attendance = input().split()
    records.append([name, int(marks), float(attendance)])

df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students")
    print("Name Marks Attendance")
    for _, student in eligible.iterrows():
        print("{} {} {:.2f}".format(
            student["Name"], student["Marks"], student["Attendance"]
        ))

print("Total Eligible:", len(eligible))
