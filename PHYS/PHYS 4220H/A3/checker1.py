import numpy as np
from scipy.constants import c

ab = 7 / 4
goal = 3.5
arr = np.ndarray(shape=(10, 10))
for m in range(10):
    for n in range(10):
        arr[m, n] = np.sqrt((m)**2 + ((ab)**2) * (n)**2)
print(arr)
