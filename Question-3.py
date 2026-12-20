import os
os.environ["OPENBLAS_NUM_THREADS"] ="1"
import pandas as pd
a = pd.DataFrame(eval(input()))
b = pd.DataFrame(eval(input()))
print("Original DataFrames: ")
print(a)
print("--------------------")
print(b)
print()
print("Merged Data (keys from data1):")
print(pd.merge(a, b, on = ['key1', 'key2'], how = 'left'))
print()
print("Merged Data (keys from data2):")
print(pd.merge(b, a, on = ['key2', 'key1'], how = 'left'))
print()