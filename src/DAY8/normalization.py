import numpy as np

np.random.seed(0)  # for reproducibility
scores = np.random.randint(50, 101, size=(5, 3))

subject_means = scores.mean(axis=0)

#Subtract mean using broadcasting
centered_scores = scores - subject_means

# Output
print("Original Scores:")
print(scores)

print("\nSubject-wise Means:")
print(subject_means)

print("\nCentered Scores (After Broadcasting):")
print(centered_scores)
