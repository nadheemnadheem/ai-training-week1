import numpy as np

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 70]
])
print (marks)


print("Shape:", marks.shape)
print("Data Type", marks.dtype)
print("Size", marks.size)


print("First two students:")
print(marks[:2])

print("Last subject:")
print(marks[:, 2])

print("Students averages:", np.mean(marks, axis=1))
print("Subject averages:", np.mean(marks, axis=0))

grace_marks = marks + 5

print("Mark after adding grace marks:")
print(grace_marks)

weight = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks,weight)
print("Weighted scores:", weighted_scores)