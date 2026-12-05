# sectionA_Conceptual + Code:
# Q1 :
# calculates the correlation between numeric columns,
# by writing numeric_only=True we ask pandas to use only
# columns containing numbers and ignore columns containing text.
# it is necessary because in dataframe we might have both text
# and numerical data so it helps to prevent errors.
# print(df.corr(numeric_only=True))

# Q2:
# 1) X1 and X2 has the strongest relationship
# because their correlation is 0.92,
# however X3 and X4 also have a strong relationship.
# 2) No, a negative correlation doesn't mean a weak relationship.
# it means a negative relationship. for example as one variable increases,
# the other variable tends to decrease.
# 3) it depends on the prediction model but
# I would consider keeping only one of them
# because they have a strong correlation of 0.92
# and they may contain similar information,
# which could cause multicollinearity


# sectionB – Outlier Investigation:

import pandas as pd

salary = pd.DataFrame({
    'Salary': [28000, 30000, 32000, 29000, 31000, 30500, 29500]
})

# 1):
# calculates the mean salary
print(' mean salary :', salary['Salary'].mean())
# calculates the median salary
print('median salary :', salary['Salary'].median())
# calculates the standard deviation
print('salary standard deviation :', salary['Salary'].std())
# calculates the skewness of the salary
print('salary skewness :', salary['Salary'].skew())

# 2):
# Add an executive salary of £250,000
salary.loc[len(salary)] = 250000

# 3):
# calculates the mean salary
print(' new mean salary :', salary['Salary'].mean())
# calculates the median salary
print('new median salary :', salary['Salary'].median())
# calculates the standard deviation
print('new salary standard deviation :', salary['Salary'].std())
# calculates the skewness of the salary
print('new salary skewness :', salary['Salary'].skew())

# 4): the standard deviation changed most,
# the mean and the skewness also increases significantly
# the median is most robust.
# skewness is sensitive because an extreme value can cause
# a long tail on one side of the distribution

# Section C – Normal Distribution Application:
# 1):
# import numpy to generate random numbers
import numpy as np

# generates 1000 exam scores with a mean of 65 and standard deviation of 10
scores = np.random.normal(loc=65, scale=8, size=1000)

# 2):

import matplotlib.pyplot as plt

plt.hist(scores, bins=10)
plt.show()

# 3):
# calculates the percentage of the students whose scores are above 80
above_80 = (scores > 80).mean() * 100
print("percentage above 80", above_80)

# calculates the percentage of scores below 50
below_50 = (scores < 50).mean() * 100
print("percentage below 50", below_50)

# 4):
# sigma = 15
scores = np.random.normal(loc=65, scale=15, size=1000)
import matplotlib.pyplot as plt

plt.hist(scores, bins=10)
plt.show()

# changing sigma to 15 causes the exam scores to become more spread out.
# the mean still is 65, but more scores may be far from the mean.

# mean = 75
scores = np.random.normal(loc=75, scale=8, size=1000)
import matplotlib.pyplot as plt

plt.hist(scores, bins=10)
plt.show()

# changing the mean from 65 to 75 shifts the distribution to the right.

# Section D – Mini Analyst Report for analytical thinking:
# central tendency shows the centre of typical value of a dataset.
# and depending on the type of data it could be mean , median or mode

# dispersion shows how spread out the values are in a dataset
# and standard deviation measures it.

# skewness shows us whether a dataset is symmetric or skewed to one side.

# correlation shows the strength and direction of the relationship between two variables.

# a normal distribution is bell shaped and shows how values are spread out around the mean.
# most values are close to the mean.

# outlier is an unusual value that is much higher or lower than the other values in a dataset.
