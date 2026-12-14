students = {"Alice": 73, "Charlie": 64, "Sam": 72, "Anna": 82, "Timothy": 100}
avg = 0
for value in students.values():
    avg += value

avg /= len(students)
print("Average:", avg)
print(f"Highest score: {max(students.values())}: {max(students, key=students.get)}")
print(f"Lowest score: {min(students.values())}: {min(students, key=students.get)}")
student = input("Enter a student name: ")
if students.get(student) is not None:ce
    print(f"{student} is graded {students[student]}")
else:
    print("Unknown student! Try a different name.")