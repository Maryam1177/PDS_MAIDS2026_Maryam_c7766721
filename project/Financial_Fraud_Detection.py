import pandas as pd
import os
import matplotlib
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# reads the datasets
df = pd.read_csv("../project/Financial_Transactions.csv")

#print(df.head())
#check if any null values are in dataset
print(df.isnull().sum())
#print(df.info())
#print(df.describe())
#print(df.duplicated())

df = df.dropna()



