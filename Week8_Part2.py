# Create a dataset representing study hours and exam scores.
import pandas as pd

data = {"Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "Exam_Score": [40, 42, 50, 55, 60, 65, 70, 75, 85, 90]
        }
df = pd.DataFrame(data)
print(df)

# feature (x): Hours_studied
# target variable (y): Exam_score


# Task 2 – Visualise the Data:

import matplotlib.pyplot as plt

# draws a scatter plot using study hours on the x_axis
# and exam scores on the y_axis
plt.scatter(df["Hours_Studied"], df["Exam_Score"])
# labels the x_axis
plt.xlabel("Hours Studied")
# labels the y_axis
plt.ylabel("Exam Score")
# adds a title to the graph
plt.title("Study Hours vs Exam Score")
# shows the graph
plt.show()

import matplotlib.pyplot as plt

plt.scatter(df["Hours_Studied"], df["Exam_Score"])
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()

# Hours Studied is the x because it is independent variable.
# Exam Score is the target variable y  because it is dependent variable.

import matplotlib.pyplot as plt

plt.scatter(df["Hours_Studied"], df["Exam_Score"])
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()

# Yes it is roughly linear because all the points are close to a straight line.

# Task3– Prepare Training Data:

# x is the feature, it displays the study hours, we use it to predict exam scores
X = df[["Hours_Studied"]]
# y is the target and it displays the exam scores we want to predict
y = df["Exam_Score"]

# Task 4 – Split the Dataset:

from sklearn.model_selection import train_test_split

# splits the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# we split the data into training and testing
# because we need to train the model to make predictions.
# then we need to test the model to check how well it works  with new data.

# Task 5 – Train the Mode:

from sklearn.linear_model import LinearRegression
# creates a linear regression model
model = LinearRegression()
# trains the model with training data
model.fit(X_train, y_train)


# Task 6 – Make Predictions
# for testing it uses the trained model to predict exam scores
predictions = model.predict(X_test)

print(predictions)

# Task 7 – Evaluate the Model:

from sklearn.metrics import mean_squared_error, r2_score

mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Mean Squared Error:", mse)

print("R² Score:", r2)

# MSE stands for mean squared error that shows
# how different the actual exam scores are from the predicted exam scores

# R2 shows how well the model fits the data

# Task 8 – Visualise the Regression Line:

plt.scatter(X, y)
# draws the model's predicted regression line in red color
plt.plot(X, model.predict(X), color="red")
# adds a label to the x_axis ( Hours studied)
plt.xlabel("Hours Studied")
# adds a label to the y_axis
plt.ylabel("Exam Score")

plt.show()


# Task 9 – Make a Prediction:
# predicts the exam score for a student who studies 7.5 hours
model.predict([[7.5]])

# Challenge 1:
data = {"Hours_Studied": [1, 4, 6, 7, 8, 9, 11],
        "Attendance": [5, 6, 6, 8, 9, 10, 10],
        "Exam_Score": [35, 40, 50, 60, 67, 73, 75]
        }
df = pd.DataFrame(data)
x = df[["Hours_Studied", "Attendance"]]
y = df["Exam_Score"]

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=50
)

model = LinearRegression()
model.fit(x_train, y_train)

predictions = model.predict(x_test)

print(predictions)

# challenge 2:

data = {"Hours_Studied": [1, 6, 6, 8, 14, 20, 40],
        "Exam_Score": [1, 10, 50, 55, 70, 75,100]
        }
df = pd.DataFrame(data)
x = df[["Hours_Studied"]]
y = df["Exam_Score"]
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=50
)

model = LinearRegression()
model.fit(x_train, y_train)
predictions = model.predict(x_test)

print(predictions)

mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Mean Squared Error:", mse)

print("R² Score:", r2)

# No it doesn't perform well because the mse is high
# and the R2 is negative. this means the model is not predicting well on the testing data