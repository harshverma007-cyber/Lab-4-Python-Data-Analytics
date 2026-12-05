import pandas as pd

n = int(input())
records = []

for i in range(n):
    data = input().split()
    name = data[0]
    marks = list(map(float, data[1:4]))
    attendance = float(data[4])

    average = sum(marks) / 3
    result = "Pass" if min(marks) >= 40 and attendance >= 75 else "Fail"

    records.append([name, marks[0], marks[1], marks[2],
                    attendance, average, result])

df = pd.DataFrame(records, columns=[
    "Name", "Subject1", "Subject2", "Subject3",
    "Attendance", "Average", "Result"
])

class_average = df["Average"].mean()
topper = df.loc[df["Average"].idxmax()]
passed = df[df["Result"] == "Pass"]
failed = df[df["Result"] == "Fail"]

print("Class Average: {:.2f}".format(class_average))
print("Topper: {} ({:.2f})".format(topper["Name"], topper["Average"]))
print("Students Passed:", len(passed))

if failed.empty:
    print("Students Failed: None")
else:
    print("Students Failed:", ", ".join(failed["Name"].tolist()))

df.to_csv("student_report.csv", index=False, float_format="%.2f")
print("Saved student_report.csv")
