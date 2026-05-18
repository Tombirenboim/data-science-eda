import pandas as pd
import numpy as np
import math
import os


df = pd.read_csv("data/allDogDescriptions.csv")
size = os.path.getsize("data/allDogDescriptions.csv")
size_mb = size / (1024 * 1024)

print("File size in bytes:", size)
print("File size in MB:", size_mb, "MB")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])
print("Column names:", df.columns.tolist())

#print("Data types of each column:")
#print(df.dtypes)
#print("index:", df.index)

missing = df.isnull().sum()

missing_percent = (df.isnull().sum() / len(df)) * 100

print(missing.sort_values(ascending=False))

print(missing_percent.sort_values(ascending=False))