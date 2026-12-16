import numpy as np
import matplotlib.pyplot as plt

# student Names
student = np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

# Marks
marks = np.array([
    [78,85,94,82],
    [89,35,96,79],
    [92,88,85,91],
    [76,90,87,84],
    [83,79,93,86]
])

subjects = ["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)

# Calculate subject wise average
sub_avg = marks.mean(axis=0)

# Calculate student wise average
student_avg = marks.mean(axis=1)

print("Subject wise average:",sub_avg)
print("Student wise average:",student_avg)

# 1. Line graph - subjective average
plt.plot(subjects,sub_avg,color="blue", marker = "*",linestyle ="-",linewidth=2,markersize=8)
plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0,100)
plt.grid(True)
plt.show()