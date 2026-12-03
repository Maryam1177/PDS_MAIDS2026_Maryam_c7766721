# Tutorial 3.2 : Titanic case study
import pandas as pd
import seaborn as sns

df = sns.load_dataset('titanic')  # loads the titanic dataset from seaborn into df
print(df.head())  # shows the first 5 rows

# Task 1: Dataset Understanding
print(df.shape)  # shows how many rows and columns the dataset has
print(df.columns)  # shows the name of the columns
print(df.head())  # shows the first 5 rows
# the target variable is survived column

# Task 2: Data Quality & Missing Values
print(df.isna().sum())  # counts the missing values in each column
# age, deck, embarked, embark_town

# I filled missing ages with the median, so I don't lose 177 passengers.
df.isna().sum()
df['age'] = df['age'].fillna(df['age'].median())

# Task 3:  Survival Rates by Category
print(df.groupby('sex')['survived'].mean())  # shows the survival rate for men and women
print(df.groupby('class')['survived'].mean())  # shows the survival rate for each class
print(df.groupby('embark_town')['survived'].mean())  # shows the survival rate for embark town

# Task 4: Filtering & Queries
print(len(df.query("sex =='female' and `class` =='First'")))  # 94 Passengers are female and in first class.

print(df.query("age <16")['survived'].mean())  # 0.5903614457831325 is the survival rate of children age < 16.

print(df.query("sex == 'male' and `class` =='Third'")['survived'].mean())
# 0.13544668587896252 is the survival rate of male in third class.

# Task 5: Derived Column: Child vs Adult
df['age_group'] = 'adult'  # creates a new column and labels everyone as adult
df.loc[df['age'] < 16, 'age_group'] = 'child'  # changes the label from adult to child where the age is less tan 16.

print(df.groupby('age_group')['survived'].mean())

# Task 6 :
# puts the passengers into groups by class and sex, then counts the passengers
# and calculates the survival rate of each group
summary_table = df.groupby(['class', 'sex'])['survived'].agg(['count', 'mean'])
# shows the groups sorted from the highest survival rate to the lowest
print(summary_table.sort_values('mean', ascending=False))

# task 7: Final Reporting Output
final = df.groupby(['sex', 'class'])['survived'].agg(['count', 'mean']).reset_index()
final.columns = ['sex', 'class', 'passenger_count', 'survival-rate']
print(final.sort_values('survival-rate', ascending=False))
