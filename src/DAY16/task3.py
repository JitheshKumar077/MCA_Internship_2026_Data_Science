 # ==========================================
# Central Limit Theorem Demonstration
# ==========================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# For reproducibility
np.random.seed(42)

# ------------------------------------------
# Step 1: Create a heavily skewed population
# ------------------------------------------
population = np.random.exponential(scale=50000, size=100000)

# ------------------------------------------
# Step 2: Take 1000 samples (size = 30)
# ------------------------------------------
sample_means = []

for i in range(1000):
    sample = np.random.choice(population, size=30)
    sample_mean = np.mean(sample)
    sample_means.append(sample_mean)

sample_means = np.array(sample_means)

# ------------------------------------------
# Step 3: Plot histogram of sample means
# ------------------------------------------
plt.figure(figsize=(8,5))
plt.hist(sample_means, bins=30, density=True)

# Overlay Normal Curve
mu = np.mean(sample_means)
sigma = np.std(sample_means)

x = np.linspace(min(sample_means), max(sample_means), 500)
plt.plot(x, norm.pdf(x, mu, sigma))

plt.title("Central Limit Theorem Demonstration")
plt.xlabel("Sample Means")
plt.ylabel("Density")
plt.show()

# ------------------------------------------
# Step 4: Print Results
# ------------------------------------------
print("Population Mean:", round(np.mean(population), 2))
print("Mean of Sample Means:", round(mu, 2))
print("Standard Deviation of Sample Means:", round(sigma, 2))
