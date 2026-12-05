import pandas as pd
import seaborn as sns

df = sns.load_dataset('tips')  # fetches the tips dataset from seaborn into df
print(df.head())  # shows the first 5 rows

# Task 1: First Look at the Dataset

print(df.shape)  # shows how many rows and columns the dataset has
print(df.columns)  # shows the names of the columns
print(df.dtypes)  # shows the data type of each column
print(df.info())  # shows a summary of the table

# 1- rows: 244, columns : 7
# 2- numeric: total_bill , tip , size
# 3- categorical: sex , day, time, smoker

# Task 2: Selection & Indexing
print(df[['total_bill', 'tip', 'day', 'time']].head())  # shows the first 5 rows of these columns
print(df.iloc[0])  # shows the first row
print(df.iloc[10:20])  # shows rows 10 to 19
print(df.loc[0:5, ['total_bill', 'tip']])  # shows rows 0 to 5  of total bill and tip

# Mini_task:
print(df.tail())  # shows the 5 last rows
print(df.loc[20:30, ['total_bill', 'size']])

# Task 4: Filtering & Querying
print(df[df['day'] == 'Sun'])  # shows only sunday rows
print(df[(df['day'] == 'Sun') & (df['total_bill'] > 20)])  # shows only sunday rows where the total bill is more than 20
print(df.query("day == 'Sun' and total_bill > 20"))  # shows only sunday rows where the total bill is more than 20

# Mini_task:

print(df[(df['time'] == 'Dinner') & (df['total_bill'] > 25)])  # shows all dinner records where total bill more than 20
print(len(df[(df['time'] == 'Dinner') & (df['total_bill'] > 25)]))  # count them

# Task 5: Summary & Group Insights
print(df.describe())  # shows summary statistics of the numeric columns
print(df.groupby('day')['tip'].mean())  # shows the average tip for each day
print(df.groupby('sex')[['total_bill', 'tip']].mean())  # shows the average bill and tip for men and women

# Mini_ challenge:
# 1) Sunday has the highest average tip.
# 2) Dinner
print(df.groupby('time')['total_bill'].mean())

# Reflection and Discussion:
# 1 - Selection chooses rows or columns by position or name.
# Filtering keeps only the rows that match a rule.

# 2 - Query is shorter and reads like a sentence.

# 3 - Sunday has the highest average tip and men gave a higher tip than women on average.
