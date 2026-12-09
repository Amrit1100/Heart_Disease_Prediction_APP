import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import warnings 

warnings.filterwarnings("ignore")

df = pd.read_csv("insurance.csv")
print(df.shape)
print(df.head())
print(df.info())
print(df.describe())
print(70*"*")
print(df.isnull().sum())

print(df.columns)

numeric_columns = ["age", "bmi", "children", "charges"]

# for col in numeric_columns:
#     plt.figure(figsize=(6,4))
#     plt.title(f"Distribution of {col}")
#     sns.histplot(df[col], bins=20, kde = True)

# plt.show() 
plt.figure(figsize=(6,4))
sns.countplot(df["sex"])
