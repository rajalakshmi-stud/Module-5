import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
arr = np.array(eval(input()))
arr = arr.reshape(4, 3)
print(arr)
print(arr[:, 1].sum())