
import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [92, 87, 85, 80],
    [78, 95, 89, 84],
    [88, 82, 92, 90]
])

subject_avg = np.mean(student_scores, axis=0)

subjects = ["Math", "Science", "English", "History"]

print("Average marks for each subject:")

for i in range(4):
    print(subjects[i], ":", subject_avg[i])

highest_index = np.argmax(subject_avg)

print("\nSubject with highest average:",
      subjects[highest_index])
print("Highest average mark:", subject_avg[highest_index])
