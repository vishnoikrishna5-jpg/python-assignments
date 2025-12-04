# Name - krishna vishnoi
# Rollno. - 2501060020
# Course - Programming for Problem Solving using Python
# Program - BCA (AI & DS)
"""



from turtle import pd


print("STUDENT GRADE ANALYZER")

num = int(input("Enter number of students: "))

names = []
marks = []

for i in range(num):
    n = input("Enter name: ")
    names.append(n)
    m = int(input("Enter marks: "))
    marks.append(m)

data = {"Name": names, "Marks": marks}
df = pd.DataFrame(data)

grades = []

for m in df["Marks"]:
    if m >= 90:
        grades.append("A")
    elif m >= 80:
        grades.append("B")
    elif m >= 70:
        grades.append("C")
    elif m >= 60:
        grades.append("D")
    else:
        grades.append("F")

df["Grade"] = grades

print("\nRESULT TABLE\n")
print(df)

print("\nAverage Marks:", df["Marks"].mean())
print("Median Marks:", df["Marks"].median())