import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression
import pickle

# reads the diabetes dataset and keeps it in a dataframe
dataframe = pd.read_csv('../data/diabetes(1).csv')
# changes the dataframe into a numpy array
array = dataframe.values
# selects all the rows and the first 8 columns as the features (X)
X = array[:, 0:8]
# selects all rows and the 9 column as the target (y)
Y = array[:, 8]
# considers 33 % of the dataset for testing
test_size = 0.33

seed = 7

# splits the dataset into training and testing sets
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y,
                                                                    test_size=test_size, random_state=seed)
# Fit the model on training set
# creates a logistic regression model
model = LogisticRegression(solver='lbfgs', max_iter=1000)
# trains the model with training data                          )
model.fit(X_train, Y_train)


# save the model to disk
# chooses a file name for the saved model
filename = '../finalized_model.sav'
# saves the trained model to the file using pickle
pickle.dump(model, open(filename, 'wb'))

# loads the saved model from the file
loaded_model = pickle.load(open(filename, 'rb'))
# checks the loaded model by using the testing data
result = loaded_model.score(X_test, Y_test)

print(result)

#Exercise Task 1:
# as a software engineer, I need to
# # have enough knowledge about the model to use it safely
# but I can use a trained model
# without knowing exactly how it has been trained, however,
# for example I can use the saved diabetes model in an
# application while I haven't trained it myself.

# Exercise Task 2:
# I chose the CO(GT) column to create a target (y)
import pickle
import pandas as pd
from sklearn.linear_model import model_selection
from sklearn.linear_model import linearRegression

air_df=pd.read_csv('../data/AirQualityUCI.csv', sep=';',decimal='')
air_df= air_df.dropna(axis=1, how='all').dropna()

x = air
dataframe = pd.read_excel('../data/AirQualityUCI.xlsx')
print(dataframe.head())
dataframe.info()
print(dataframe.isna().sum())