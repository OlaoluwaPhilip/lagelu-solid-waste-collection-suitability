"""
AHP weight and consistency calculation for the Lagelu LGA
solid waste collection point suitability model.

Reproduces the criterion weights reported in the thesis
(Table 4.11) from the pairwise comparison matrix (Table 4.10).
"""
import numpy as np

criteria = [
    "Distance to Roads",
    "Population Density",
    "Land Use/Land Cover",
    "Building Density",
    "Distance to Drainage",
    "Slope",
]

# Pairwise comparison matrix (Saaty 1-9 scale)
M = np.array([
    [1,   2,   3,   3,   5,   7],
    [1/2, 1,   2,   2,   4,   6],
    [1/3, 1/2, 1,   1,   3,   5],
    [1/3, 1/2, 1,   1,   3,   5],
    [1/5, 1/4, 1/3, 1/3, 1,   3],
    [1/7, 1/6, 1/5, 1/5, 1/3, 1],
])

# Principal eigenvector gives the weights
eigvals, eigvecs = np.linalg.eig(M)
i = np.argmax(eigvals.real)
lambda_max = eigvals[i].real
weights = eigvecs[:, i].real
weights = weights / weights.sum()

# Consistency check
n = M.shape[0]
RI = {3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41}[n]
CI = (lambda_max - n) / (n - 1)
CR = CI / RI

print(f"{'Criterion':<24}{'Weight':>10}")
for name, w in sorted(zip(criteria, weights), key=lambda x: -x[1]):
    print(f"{name:<24}{w * 100:>9.2f}%")

print(f"\nlambda_max = {lambda_max:.3f}")
print(f"CI = {CI:.3f}, RI = {RI}, CR = {CR:.3f}")
print("Consistent (CR < 0.10)" if CR < 0.10 else "Inconsistent: revise judgements")
