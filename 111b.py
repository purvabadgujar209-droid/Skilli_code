students = pd.DataFrame({
    "Student_ID": [1, 2, 3],
    "Name": ["Amit", "Riya", "John"]
})

marks = pd.DataFrame({
    "Student_ID": [1, 2, 3],
    "Marks": [80, 90, 75]
})

result = pd.merge(students, marks, on="Student_ID")

print(result)