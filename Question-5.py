import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pandas as pd
a = pd.Series(eval(input()))
b = pd.Series(eval(input()))
print("Addition of two Series: ")
print(a + b)
print()
print("Subtraction of two Series: ")
print( a - b)