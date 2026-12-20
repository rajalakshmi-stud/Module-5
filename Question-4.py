import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
import ast
import sys
a = np.array(ast.literal_eval(sys.stdin.read().strip()))
a[a % 2 == 1] = -1
print(a)