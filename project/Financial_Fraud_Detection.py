import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle
import gradio as gr
import warnings
from sklearn.metrics import confusion_matrix, recall_score, precision_score, f1_score

warnings.filterwarnings('ignore')

# reads the dataset
df = pd.read_csv("../project/Financial_Transactions.csv")
df.info()
print(df.head())
print(df.shape)

# checks whether there are any duplicated rows.
print('duplicated rows =', df.duplicated().sum())

# deletes the balance columns because they are not reliable
# and the name columns because they are not needed
df = df.drop(['nameOrig', 'oldbalanceOrg', 'newbalanceOrig',
              'nameDest', 'oldbalanceDest', 'newbalanceDest'], axis=1)
print(df.head())
print(df.shape)

# checks if there is any missing value because the model cannot work with empty cells
print(df.isnull().sum())

df_without_null = df.dropna()
print(df_without_null.shape)

df_with_null = (len(df) - len(df_without_null))
print(df_with_null)

# shows the percentage of the rows which have the missing values.
print('% of rows with missing values =', df_with_null / (len(df)) * 100)

# discovers the fraud rows
fraud_rows = df[df['isFraud'] == 1]
print(fraud_rows.shape)

fraud_rows_without_null = fraud_rows.dropna()
print(fraud_rows_without_null.shape)

fraud_rows_with_null = (len(fraud_rows) - len(fraud_rows_without_null))
print('fraud_rows_with_null =', fraud_rows_with_null)

print('% of fraud rows with missing values =', (fraud_rows_with_null / len(fraud_rows) * 100))

# discovers the genuine rows
genuine_rows = df[df['isFraud'] == 0]
print(genuine_rows.shape)

genuine_rows_without_null = genuine_rows.dropna()
print(genuine_rows_without_null.shape)

genuine_rows_with_null = (len(genuine_rows) - len(genuine_rows_without_null))
print('genuine_rows_with_null =', genuine_rows_with_null)

print('% of genuine rows with missing values =', (genuine_rows_with_null / len(genuine_rows) * 100))

# discovers the TRANSFER rows
transfer_rows = df[df['type'] == 'TRANSFER']
print(transfer_rows.shape)

transfer_rows_without_null = transfer_rows.dropna()
print(transfer_rows_without_null.shape)

transfer_rows_with_null = (len(transfer_rows) - len(transfer_rows_without_null))
print('transfer_rows_with_null =', transfer_rows_with_null)

print('% of TRANSFER rows with missing values =', (transfer_rows_with_null / len(transfer_rows) * 100))

# discovers the CASH_OUT rows
cash_out_rows = df[df['type'] == 'CASH_OUT']
print(cash_out_rows.shape)

cash_out_rows_without_null = cash_out_rows.dropna()
print(cash_out_rows_without_null.shape)

cash_out_rows_with_null = (len(cash_out_rows) - len(cash_out_rows_without_null))
print('cash_out_rows_with_null =', cash_out_rows_with_null)

print('% of CASH_OUT rows with missing values =', (cash_out_rows_with_null / len(cash_out_rows) * 100))

# discovers the PAYMENT rows
payment_rows = df[df['type'] == 'PAYMENT']
print(payment_rows.shape)

payment_rows_without_null = payment_rows.dropna()
print(payment_rows_without_null.shape)

payment_rows_with_null = (len(payment_rows) - len(payment_rows_without_null))
print('payment_rows_with_null = ', payment_rows_with_null)

print('% of PAYMENT rows with missing values =', (payment_rows_with_null / len(payment_rows) * 100))

# discovers the CASH_IN rows
cash_in_rows = df[df['type'] == 'CASH_IN']
print(cash_in_rows.shape)

cash_in_rows_without_null = cash_in_rows.dropna()
print(cash_in_rows_without_null.shape)

cash_in_rows_with_null = (len(cash_in_rows) - len(cash_in_rows_without_null))
print('cash_in_rows_with_null =', cash_in_rows_with_null)

print('% of CASH_IN rows with missing values =', (cash_in_rows_with_null / len(cash_in_rows) * 100))

# discovers the DEBIT rows
debit_rows = df[df['type'] == 'DEBIT']
print(debit_rows.shape)

debit_rows_without_null = debit_rows.dropna()
print(debit_rows_without_null.shape)

debit_rows_with_null = (len(debit_rows) - len(debit_rows_without_null))
print('debit_rows_with_null =', debit_rows_with_null)

print('% of DEBIT rows with missing values =', (debit_rows_with_null / len(debit_rows) * 100))

max_step = df['step'].max()
print('max step =', max_step)

# if each step is one hour, 743 hours divided by 24 is about 31 days
# and it is close to 30 days (case study).
step_scale = max_step / 24
print('step scale =', step_scale)

one_week_hour = 7 * 24
print('one_week_hour =', one_week_hour)

first_week_transactions = df[df['step'] <= one_week_hour]
print(first_week_transactions)

first_week_transactions_without_null = first_week_transactions.dropna()
print(first_week_transactions_without_null.shape)

first_week_transactions_with_null = (len(first_week_transactions) - len(first_week_transactions_without_null))
print('first_week_transactions_with_null =', first_week_transactions_with_null)

print('% of first week rows with missing values =', (first_week_transactions_with_null /
                                                     len(first_week_transactions) * 100))

two_week_hours = 14 * 24
print('two week hours =', two_week_hours)
second_week_transactions = df[df['step'].between(one_week_hour + 1, two_week_hours)]
print(second_week_transactions)

second_week_transactions_without_null = second_week_transactions.dropna()
print(second_week_transactions_without_null.shape)

second_week_transactions_with_null = (len(second_week_transactions) - len(second_week_transactions_without_null))
print('second_week_transactions_with_null =', second_week_transactions_with_null)

print('% of second week rows with missing values =', (second_week_transactions_with_null
                                                      / len(second_week_transactions) * 100))

three_week_hours = 21 * 24
print('three week hours =', three_week_hours)
third_week_transactions = df[df['step'].between(two_week_hours + 1, three_week_hours)]
print(third_week_transactions)

third_week_transactions_without_null = third_week_transactions.dropna()
print(third_week_transactions_without_null.shape)

third_week_transactions_with_null = (len(third_week_transactions) - len(third_week_transactions_without_null))
print('third_week_transactions_with_null =', third_week_transactions_with_null)

print('% of third week rows with missing values =',
      (third_week_transactions_with_null / len(third_week_transactions) * 100))

remaining_days_hours = 743
remaining_days_transactions = df[df['step'].between(three_week_hours + 1, remaining_days_hours)]
print(remaining_days_transactions)

remaining_days_transactions_without_null = remaining_days_transactions.dropna()
print(remaining_days_transactions_without_null.shape)

remaining_days_transactions_with_null = (
        len(remaining_days_transactions) - len(remaining_days_transactions_without_null))
print('remaining_days_transactions_with_null =', remaining_days_transactions_with_null)

print('% of remaining days rows with missing values =',
      (remaining_days_transactions_with_null / len(remaining_days_transactions) * 100))

fraud_df = df[df['isFraud'] == 1]
print(fraud_df.shape)

fraud_percentage = (len(fraud_df)) / (len(df)) * 100
print('fraud percentage before dropping the missing values =', fraud_percentage)

# deletes the rows which have missing values as they are most likely MCAR.
df = df.dropna(axis=0)

print(df.shape)
print(df.head())

# checks to ensure there is no more missing value
print(df.isnull().sum())

new_fraud_df = df[df['isFraud'] == 1]
print(new_fraud_df.shape)

new_fraud_percentage = (len(new_fraud_df)) / (len(df)) * 100
print('new_fraud_percentage =', new_fraud_percentage)

# shows the difference percentage of fraud before and after dropping the missing values.
print('difference fraud before and after =', fraud_percentage - new_fraud_percentage)

# shows the minimum number of the step column.
print('min step =', df['step'].min())

# shows the value names in the type column.
print(df['type'].unique())

print('max amount =', df['amount'].max())
print('min amount =', df['amount'].min())

zero_transaction = df[df['amount'] == 0]
print('number of zero transactions =', len(zero_transaction))

print(zero_transaction)

high_value_transaction = df[df['amount'] >= 10000000]
print('number of 10 million or more transactions =', len(high_value_transaction))
print(high_value_transaction)

high_value_fraud = high_value_transaction[high_value_transaction['isFraud'] == 1]
print(high_value_fraud)

# fraud percentage among the transactions whose amount is 10,000,000 or more.
high_value_fraud_percentage = (len(high_value_fraud) / len(high_value_transaction) * 100)
print('high value fraud percentage =', high_value_fraud_percentage)

# high value percentage among the fraud transactions
fraud_with_high_value_percentage = (len(high_value_fraud) / len(new_fraud_df) * 100)
print('fraud with high value percentage =', fraud_with_high_value_percentage)

# shows the value names in the Amount Category column
print(df['Amount Category'].unique())

# shows the range of the amount for each category
print(df.groupby('Amount Category')['amount'].max())
print(df.groupby('Amount Category')['amount'].min())

# shows the mean, median and skewness of the 'amount' column
print('mean amount =', df['amount'].mean())
print('median amount =', df['amount'].median())
print('skew amount =', df['amount'].skew())

# shows the frequency distribution of the 'amount' column to represent its skewness.
plt.hist(df['amount'])
plt.title('Histogram of amount')
plt.xlabel('Amount')
plt.ylabel('Frequency')
plt.show()

# shows the mode of the 'type' column
print(df['type'].mode())

# shows the fraud rate of each transaction type.
print(df.groupby('type')['isFraud'].mean() * 100)

X = np.array(['CASH_IN', 'CASH_OUT', 'DEBIT', 'PAYMENT', 'TRANSFER'])
# these numbers are taken from the result of the groupby() method.
y = np.array([0, 42.099579, 0, 0, 75.552081])

plt.bar(X, y, color='blue')

plt.title('The fraud rate of each transaction type')
plt.xlabel('Transaction type')
plt.ylabel('% Fraud rate')

plt.show()

print(df.groupby('Amount Category')['isFraud'].mean() * 100)

X = np.array(['Low', 'Medium', 'High'])
y = np.array([10.052448, 31.755078, 90.111643])

plt.bar(X, y, color='green')

plt.title('The fraud rate of each amount category')
plt.xlabel('Amount category')
plt.ylabel('% Fraud rate')

plt.show()

fraud_first_week = first_week_transactions_without_null[first_week_transactions_without_null['isFraud'] == 1]
fraud_rate_first_week = len(fraud_first_week) / len(first_week_transactions_without_null) * 100
print('fraud rate first week =', fraud_rate_first_week)

fraud_second_week = second_week_transactions_without_null[second_week_transactions_without_null['isFraud'] == 1]
fraud_rate_second_week = len(fraud_second_week) / len(second_week_transactions_without_null) * 100
print('fraud rate second week =', fraud_rate_second_week)

fraud_third_week = third_week_transactions_without_null[third_week_transactions_without_null['isFraud'] == 1]
fraud_rate_third_week = len(fraud_third_week) / len(third_week_transactions_without_null) * 100
print('fraud rate third week =', fraud_rate_third_week)

fraud_remaining_days = remaining_days_transactions_without_null[
    remaining_days_transactions_without_null['isFraud'] == 1]
fraud_rate_remaining_days = len(fraud_remaining_days) / len(remaining_days_transactions_without_null) * 100
print('fraud rate remaining days =', fraud_rate_remaining_days)

X = np.array(['First Week', 'Second Week', 'Third Week', 'Remaining days'])

y = np.array([28.129878239150795, 20.606486359911017, 36.37301423560966, 77.84870730928823])

plt.bar(X, y, color='red')

plt.title('The fraud rate of each period')
plt.xlabel('Period')
plt.ylabel('% Fraud rate')

plt.show()

# this is the first test of the model, and it gave an error because the type and Amount Category columns are strings
# and the model only works with numbers.
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
#
# X = df[['step', 'type', 'amount', 'Amount Category' ]]
# y = df['isFraud']
#
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=50)
# clf = LogisticRegression()
# clf.fit(X_train, y_train)

# creates the new columns with True and False values for TRANSFER and CASH_OUT,
# because the model cannot work with strings.
df['transfer'] = df['type'] == 'TRANSFER'

df['cash out'] = df['type'] == 'CASH_OUT'
print(df.head())

# shows the correlation between the numeric columns
print(df.corr(numeric_only=True))

# shows the correlation between the numeric columns and isFraud column
print('correlation with isFraud', df.corr(numeric_only=True)['isFraud'])

# when it's checked in app, it shows that it really depends on the 'step' and with the high step even when
# the 'CASH_IN' transaction type which never had fraud is chosen, it predicts fraud. As the future transactions always
# have high step, the model cannot predict correctly.
# X = df[['step', 'amount', 'cash out', 'transfer']]
# y = df['isFraud']
#
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=50)
# clf = LogisticRegression(solver='lbfgs', max_iter=1000)
# clf.fit(X_train, y_train)
#
# y_pred = clf.predict(X_test)
# print(clf.score(X_test, y_test))
#
# filename = 'model_fraud.sav'
# pickle.dump(clf, open(filename, 'wb'))
#
# loaded_model = pickle.load(open(filename, 'rb'))
# print(loaded_model.score(X_test, y_test))

# the final model without the 'step' column
X = df[['amount', 'cash out', 'transfer']]
y = df['isFraud']

# the model uses 20% of the data for testing and 80% for training and random_state makes
# the result the same every time.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=50)
clf = LogisticRegression(solver='lbfgs', max_iter=1000)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
# print('Real_fraud', y_test.sum())
# print('Fraud_predicted', y_pred.sum())
print('Model Accuracy on Test Set:', clf.score(X_test, y_test))

# calculates the confusion matrix between the y_test and y_pred.
print(confusion_matrix(y_test, y_pred))

# calculates the precision, recall and F1 between y_test and y_pred.
print('Precision:', precision_score(y_test, y_pred))
print('Recall:', recall_score(y_test, y_pred))
print('F1:', f1_score(y_test, y_pred))

# makes a graph for Accuracy, Precision, Recall and F1. It compares them.
a = np.array(['Accuracy', 'Precision', 'Recall', 'F1'])
b = np.array([clf.score(X_test, y_test), precision_score(y_test, y_pred),
              recall_score(y_test, y_pred), f1_score(y_test, y_pred)])
plt.bar(a, b, color='navy')
plt.title('Model performance metrics')
plt.xlabel('Metrics')
plt.ylabel('Score')
plt.show()


# the graph only shows the total number of the fraud predicted and does not show
# which of them were correct or not, so the confusion matrix replaces it.
# # compares the number of real fraud transactions with the number of the fraud transactions which the model predicts.
# a = np.array(['Real fraud', 'Fraud predicted'])
# b = np.array([1560, 1238])

# plt.bar(a, b, color='black')
#
# plt.title('Real fraud Vs Fraud predicted')
# plt.xlabel('Fraud source')
# plt.ylabel('Number of fraud transactions')
#
# plt.show()

# saves the model with 'pickle' and it opens it again to check whether it is saved correctly.
filename = 'model_fraud.sav'
pickle.dump(clf, open(filename, 'wb'))

loaded_model = pickle.load(open(filename, 'rb'))
print('Loaded Model Accuracy:', loaded_model.score(X_test, y_test))


# This is the first version of the app that is made based on the tutorial, but
# it does not work well as it allows the users to choose any number for cash_out and transfer
# and the other transaction types are missing.
# def fraud(step,amount,cash_out,transfer):
#     x = np.array([step,amount,cash_out,transfer])
#     prediction = loaded_model.predict(x.reshape(1, -1))
#     return prediction
#
# outputs = gr.Textbox()
# app = gr.Interface(fn=fraud,inputs=['number', 'number', 'number', 'number'],
#  outputs=outputs,description='This is a fraud model')

# this version is working with the model which includes 'step'.
# def fraud(step, amount, NAME):
#     cash_out = NAME == 'CASH_OUT'
#     transfer = NAME == 'TRANSFER'
#     x = np.array([step, amount, cash_out, transfer])
#     prediction = loaded_model.predict(x.reshape(1, -1))
#     return prediction

# app = gr.Interface(fn=fraud,inputs=['number', 'number', gr.Dropdown(label='Transaction_Type',
# choices=['TRANSFER','CASH_OUT', 'CASH_IN','DEBIT', 'PAYMENT'])],
#                                     outputs=outputs,description='This is a fraud model')


# the last version of the app which works without the 'step' column
def fraud(amount, transaction_type):
    """
    It predicts whether a transaction is fraud or not based on the transaction type and amount.
    """
    cash_out = transaction_type == 'CASH_OUT'
    transfer = transaction_type == 'TRANSFER'
    x = np.array([amount, cash_out, transfer])
    prediction = loaded_model.predict(x.reshape(1, -1))
    return prediction


# makes a dataset to evaluate the function of the app with multiple records.
df[['type', 'amount']].head(10).to_csv('example.csv', index=False)


def multiple_records(file):
    """
    It predicts whether the transactions which are in a csv file are fraud or not.
    """
    new_transactions = pd.read_csv(file)
    new_transactions['transfer'] = new_transactions['type'] == 'TRANSFER'
    new_transactions['cash out'] = new_transactions['type'] == 'CASH_OUT'
    new_transactions['prediction'] = loaded_model.predict(new_transactions[['amount', 'cash out', 'transfer']])
    return new_transactions


outputs = gr.Textbox()

app = gr.Interface(fn=fraud, inputs=['number', gr.Dropdown(label='Transaction_Type',
                                                           choices=['TRANSFER', 'CASH_OUT', 'CASH_IN', 'DEBIT',
                                                                    'PAYMENT'])],
                   outputs=outputs, description='Fraud Detection Application')

multiple_records_app = gr.Interface(fn=multiple_records, inputs=gr.File(label='Multiple Records'),
                                    outputs=gr.Dataframe(label='Fraud prediction'),
                                    description='Fraud Detection Application')

fraud_detection_app = gr.TabbedInterface([app, multiple_records_app],
                                         ['Single Transaction', 'Multiple Transaction'])
fraud_detection_app.launch(share=True)
