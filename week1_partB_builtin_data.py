# Task 1:
# Import the libraries we need
import pandas as pd  # for working with tables
import seaborn as sns  # for the built-in iris dataset

# Task 2: Loading Built-in Datasets

# Load the iris flower dataset from seaborn
iris = sns.load_dataset('iris')

# Show the first 5 rows
print(iris.head())

# one row represents one iris flower
# one column represents one attribute of the flower
# The dataset has 150 rows and 5 columns


# Task 3:Understanding Dataset Structure
# Explore the structure of the iris dataset
print(iris.shape) # it shows the number of the rows and columns.
print(iris.columns) # it shows the name of the columns
print(iris.dtypes)  # it shows the data type of each column
iris.info()  # it shows information of the whole table

# Ans: Four columns are numbers.It has 150 rows and 5 columns.
# The species column is words.


# Task 4: Data selecting and indexing

print(iris.iloc[0])  # shows the first row
print(iris.iloc[10:20])  # shows rows 10 to 19
print(iris[['sepal_length', 'petal_length']])  # shows only these 2 columns


# Task 5: conditional filtering

print(iris[iris["species"] == "setosa"]) # shows only setosa flowers
print(iris[iris['sepal_length'] > 5])   # shows flowers with sepal length bigger than 5.
print(iris[(iris["species"] == "setosa") & (iris["sepal_length"] > 5)]) # shows flowers meet both rules.

print(len(iris[iris["species"] == "setosa"])) # counts only setosa flowers (50)
print(len(iris[iris['sepal_length'] > 5]))   # counts how many flowers with sepal length bigger than 5, (118)
print(len(iris[(iris["species"] == "setosa") & (iris["sepal_length"] > 5)])) # counts the flowers meet both rules, (22).


# Task 6: Missing Data Awareness
print(iris.isna().sum())
# Ans: In real life some data might be missing so this can make our answers wrong so we always must check.

#Reflection & Diagnostic Check

# Because to get correct answers from a model, first we need to know if there is missing data
# as it could lead the model to get the wrong result.
# Selecting means choosing rows by their number while filtering means choosing rows by a rule.
# How many rows and columns are there? what does each column mean? is any data missing?
