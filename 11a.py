import matplotlib.pyplot as plt

subjects = ["Python", "DBMS", "DSA", "Java", "Maths"]
marks = [80, 75, 90, 65, 85]

plt.plot(subjects, marks)

plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Student Marks")

plt.show()