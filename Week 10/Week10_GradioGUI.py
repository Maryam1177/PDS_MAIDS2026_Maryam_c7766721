import numpy as np
import pandas as pd
import gradio as gr
import numpy as np
import pandas as pd
import gradio as gr  # makes the web app
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
import warnings

warnings.filterwarnings('ignore')
data = pd.read_csv("../data/diabetes.csv")
print(data.head())  # shows the first 5 rows
print(data.columns)  # shows the column name

x = data.drop(['Outcome'], axis=1)  # drobs the Outcome columns as it is dependant variable
y = data['Outcome']

# split data
x_train, x_test, y_train, y_test = train_test_split(x, y)

# scale data
scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.fit_transform(x_test)

# instatiate model
model = MLPClassifier(max_iter=1000, alpha=1)  # makes the model
model.fit(x_train_scaled, y_train)  # trains the model
print("Model Accuracy on training set:", model.score(x_train, y_train))
print("Model Accuracy on Test Set:", model.score(x_test, y_test))

print(data.columns)


# create a function for gradio
def diabetes(Pregnancies, Glucose, Blood_Pressure, SkinThickness, Insulin, BMI, Diabetes_Pedigree, Age):
    x = np.array([Pregnancies, Glucose, Blood_Pressure, SkinThickness, Insulin, BMI, Diabetes_Pedigree, Age])
    prediction = model.predict(x.reshape(1, -1))   # makes it in single row and
    return prediction


outputs = gr.Textbox()
app = gr.Interface(fn=diabetes,
                   inputs=['number', 'number', 'number', 'number', 'number', 'number', 'number', 'number'],
                   outputs=outputs, description="This is a diabetes model")

app.launch(share=True) # open the app and share it