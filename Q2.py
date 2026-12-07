import pandas as pd
n = int(input())
names = []
marks = []
attendance = []
for i in range(n):
    name, m, a = input().split()
    names.append(name)
    marks.append(int(m))
    attendance.append(int(a))
df = pd.DataFrame({
    "Name": names,
    "Marks": marks,
    "Attendance": attendance
})
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)
if len(eligible) > 0:
    print(eligible.to_string(index=False))
else:
    print("No Eligible Students")

print("Total Eligible:", len(eligible))
