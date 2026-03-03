import numpy as np
#original traffic matrix
T = np.array([[100, 40],
              [60, 80]])
#where:100=North-East
# 40=North-West
# 60=South=East
# 80=South=West 

# Signal optimization matrix
S = np.array([[0.9, 0.1],
              [0.2, 0.8]])
#signal timing redistributes traffic by 10%

# First signal optimization
T1 = np.dot(S, T)

# Second signal optimization - Fixed the function name here
T2 = np.dot(S, T1)

print("Original Traffic Matrix:\n", T)
print("\nAfter First Optimization:\n", T1)
print("\nAfter Second Optimization:\n", T2)


