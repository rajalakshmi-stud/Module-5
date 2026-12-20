import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import csv
header = ()
a = eval(input())
header('emp_name', 'dept', 'birth_month')
with open ("write_to_csv.csv",'w','newline=') as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(a)