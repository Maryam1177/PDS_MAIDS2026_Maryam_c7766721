# Case Study Dataset
import numpy as np

scores = np.array([
    [55, 62, 71, 68],
    [78, 85, 88, 90],
    [45, 50, 48, 52],
    [90, 92, 94, 96],
    [60, 65, 70, 75]
])

# Task 1:

print(scores.shape)
# There are 5 Students and 4 assessments.

# Task 2: Average Performance

print(scores.mean(axis=1))
print(scores.mean(axis=0))

# Task 3: Pass / Fail Analysis (Pass mark = 40)

print(np.all(scores >= 40, axis=1))  # shows True for the students who passed every assessment
print(np.sum(np.all(scores >= 40, axis=1)))  # counts the students who passed every assessment

# Task 4: High Performers (Distinction = 70 or above)

avg = scores.mean(axis=1)  # each student's average
print(avg >= 70)  # shows True for the students whose average is 70 or more
print(avg[avg >= 70])  # shows the student's average that are 70 or more

# Task 5: Normalisation

print((scores - scores.min()) / (scores.max() - scores.min()))

# Task 6: Data Filtering

print(scores[scores > scores.mean()])  # extracts all the scores above the overall mean
print(np.sum(scores > scores.mean()))  # Counts them

# Task 7: Reflection
# Because NumPy does maths on the whole grid at once with no loops and it is faster.
# Task 5 (normalising) would be the hardest because I would need loops to change every number one by one.
