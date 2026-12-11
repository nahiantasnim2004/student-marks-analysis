
import matplotlib.pyplot as plt

# Student information
print("STUDENT MARKS ANALYSIS")

students = {
    "Ayesha": 85,
    "Sara": 72,
    "Nahian": 95,
    "Mim": 48,
    "Tania": 65
}

# Display student marks
for name, marks in students.items():
    print(name, ":", marks)

# Calculate total and average
total = sum(students.values())
number_of_students = len(students)
average = total / number_of_students

print("----------------------")
print("Total Marks:", total)
print("Number of Students:", number_of_students)
print("Average Marks:", average)

# Find highest and lowest marks
highest = max(students.values())
lowest = min(students.values())

print("----------------------")
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

# Display pass and fail results
print("----------------------")
print("PASS AND FAIL RESULTS")

for name, marks in students.items():
    if marks >= 50:
        print(name, ":", "Passed")
    else:
        print(name, ":", "Failed")

# Count passed and failed students
passed = 0
failed = 0

for marks in students.values():
    if marks >= 50:
        passed += 1
    else:
        failed += 1

print("----------------------")
print("Total Passed:", passed)
print("Total Failed:", failed)

# Create a bar chart
names = list(students.keys())
marks = list(students.values())

plt.bar(names, marks)

plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.ylim(0, 100)

plt.savefig("student_marks_chart.png")
plt.show()
