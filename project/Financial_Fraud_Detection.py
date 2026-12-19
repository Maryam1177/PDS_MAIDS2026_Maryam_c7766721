import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle
import gradio as gr
import warnings

warnings.filterwarnings('ignore')

# reads the datasets
df = pd.read_csv("../project/Financial_Transactions.csv")
df.info()
print(df.head())
print(df.shape)

df = df.drop(['nameOrig', 'oldbalanceOrg', 'newbalanceOrig',
              'nameDest', 'oldbalanceDest', 'newbalanceDest'], axis=1)
print(df.head())
print(df.shape)
# checks if there is any missing value
# because the model cannot work with empty cells
print(df.isnull().sum())
print(len(df))

df_without_null = df.dropna()
print(df_without_null.shape)
print(len(df_without_null))

df_with_null = (len(df) - len(df_without_null))
print(df_with_null)
print('$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$)')
# shows the percentage of the rows which have the missing values.
print(df_with_null / (len(df)) * 100)
print('$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$')
# discovers the fraud rows
fraud_rows = df[df['isFraud'] == 1]
print(fraud_rows.shape)
print(len(fraud_rows))

fraud_rows_without_null = fraud_rows.dropna()
print(fraud_rows_without_null.shape)
print(len(fraud_rows_without_null))

print('---------------------------------')

fraud_rows_with_null = (len(fraud_rows) - len(fraud_rows_without_null))
print('fraud_rows_with_null =', fraud_rows_with_null)

print('_________________________________')

print((fraud_rows_with_null / len(fraud_rows) * 100))

print('---------------------------------')

# discovers the genuine rows
genuine_rows = df[df['isFraud'] == 0]
print(genuine_rows.shape)
print(len(genuine_rows))

genuine_rows_without_null = genuine_rows.dropna()
print(genuine_rows_without_null.shape)
print(len(genuine_rows_without_null))

print('-----------------------------------')

genuine_rows_with_null = (len(genuine_rows) - len(genuine_rows_without_null))
print('genuine_rows_with_null =', genuine_rows_with_null)

print("----------------------------------")

print((genuine_rows_with_null / len(genuine_rows) * 100))

print('***********************************')

transfer_rows = df[df['type'] == 'TRANSFER']
print(transfer_rows.shape)
print(len(transfer_rows))

transfer_rows_without_null = transfer_rows.dropna()
print(transfer_rows_without_null.shape)
print(len(transfer_rows_without_null))

print('---------------------------------')

transfer_rows_with_null = (len(transfer_rows) - len(transfer_rows_without_null))
print('transfer_rows_with_null =', transfer_rows_with_null)

print('_________________________________')

print((transfer_rows_with_null / len(transfer_rows) * 100))

print('**********************************')

# discovers the CASH_OUT rows
cash_out_rows = df[df['type'] == 'CASH_OUT']
print(cash_out_rows.shape)
print(len(cash_out_rows))

cash_out_rows_without_null = cash_out_rows.dropna()
print(cash_out_rows_without_null.shape)
print(len(cash_out_rows_without_null))

print('-----------------------------------')

cash_out_rows_with_null = (len(cash_out_rows) - len(cash_out_rows_without_null))
print('cash_out_rows_with_null =', cash_out_rows_with_null)

print("----------------------------------")

print((cash_out_rows_with_null / len(cash_out_rows) * 100))

print('===================================')

payment_rows = df[df['type'] == 'PAYMENT']
print(payment_rows.shape)
print(len(payment_rows))

payment_rows_without_null = payment_rows.dropna()
print(payment_rows_without_null.shape)
print(len(payment_rows_without_null))

print('---------------------------------')

payment_rows_with_null = (len(payment_rows) - len(payment_rows_without_null))
print('payment_rows_with_null = ', payment_rows_with_null)

print('_________________________________')

print((payment_rows_with_null / len(payment_rows) * 100))

print('**********************************')

# discovers the CASH_IN rows
cash_in_rows = df[df['type'] == 'CASH_IN']
print(cash_in_rows.shape)
print(len(cash_in_rows))

cash_in_rows_without_null = cash_in_rows.dropna()
print(cash_in_rows_without_null.shape)
print(len(cash_in_rows_without_null))

print('-----------------------------------')

cash_in_rows_with_null = (len(cash_in_rows) - len(cash_in_rows_without_null))
print('cash_in_rows_with_null =', cash_in_rows_with_null)

print("----------------------------------")

print((cash_in_rows_with_null / len(cash_in_rows) * 100))

print('$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$')

debit_rows = df[df['type'] == 'DEBIT']
print(debit_rows.shape)
print(len(debit_rows))

debit_rows_without_null = debit_rows.dropna()
print(debit_rows_without_null.shape)
print(len(debit_rows_without_null))

print('---------------------------------')

debit_rows_with_null = (len(debit_rows) - len(debit_rows_without_null))
print('debit_rows_with_null =', debit_rows_with_null)

print('_________________________________')

print((debit_rows_with_null / len(debit_rows) * 100))

print('$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$')

max_step = df['step'].max()
print(max_step)

# if each step is one hour, 743 hours divided by 24 is about 31 days
# and it is close to 30 days (case study).
step_scale = max_step / 24
print(step_scale)

one_week_hour = 7 * 24
print('one_week_hour =', one_week_hour)

first_week_transactions = df[df['step'] <= one_week_hour]
print(first_week_transactions)

first_week_transactions_without_null = first_week_transactions.dropna()
print(first_week_transactions_without_null.shape)
print(len(first_week_transactions_without_null))

print('-----------------------------------')

first_week_transactions_with_null = (len(first_week_transactions) - len(first_week_transactions_without_null))
print('first_week_transactions_with_null =', first_week_transactions_with_null)

print("----------------------------------")

print((first_week_transactions_with_null / len(first_week_transactions) * 100))

two_week_hours = 14 * 24
print(two_week_hours)
second_week_transactions = df[df['step'].between(one_week_hour + 1, two_week_hours)]
print(second_week_transactions)

second_week_transactions_without_null = second_week_transactions.dropna()
print(second_week_transactions_without_null.shape)
print(len(second_week_transactions_without_null))

print('-----------------------------------')

second_week_transactions_with_null = (len(second_week_transactions) - len(second_week_transactions_without_null))
print('second_week_transactions_with_null =', second_week_transactions_with_null)

print("----------------------------------")

print((second_week_transactions_with_null / len(second_week_transactions) * 100))

three_week_hours = 21 * 24
print(three_week_hours)
third_week_transactions = df[df['step'].between(two_week_hours + 1, three_week_hours)]
print(third_week_transactions)

third_week_transactions_without_null = third_week_transactions.dropna()
print(third_week_transactions_without_null.shape)
print(len(third_week_transactions_without_null))

print('-----------------------------------')

third_week_transactions_with_null = (len(third_week_transactions) - len(third_week_transactions_without_null))
print('third_week_transactions_with_null =', third_week_transactions_with_null)

print("----------------------------------")

print((third_week_transactions_with_null / len(third_week_transactions) * 100))

remaining_days_hours = 743
remaining_days_transactions = df[df['step'].between(three_week_hours + 1, remaining_days_hours)]
print(remaining_days_transactions)

remaining_days_transactions_without_null = remaining_days_transactions.dropna()
print(remaining_days_transactions_without_null.shape)
print(len(remaining_days_transactions_without_null))

print('-----------------------------------')

remaining_days_transactions_with_null = (
            len(remaining_days_transactions) - len(remaining_days_transactions_without_null))
print('remaining_days_transactions_with_null =', remaining_days_transactions_with_null)

print("----------------------------------")

print((remaining_days_transactions_with_null / len(remaining_days_transactions) * 100))

fraud_df = df[df['isFraud'] == 1]
print(fraud_df.shape)

fraud_percentage = (len(fraud_df)) / (len(df)) * 100
print(fraud_percentage)

# deletes the rows which have missing values as they are most likely MCAR.
df = df.dropna(axis=0)
print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')
print(df.shape)
print(df.head())

# checks to ensure there is no more missing value
print(df.isnull().sum())

new_fraud_df = df[df['isFraud'] == 1]
print(new_fraud_df.shape)

new_fraud_percentage = (len(new_fraud_df)) / (len(df)) * 100
print('new_fraud_percentage =', new_fraud_percentage)

# shows the difference percentage of fraud before and after dropping the missing values.
print((fraud_percentage) - (new_fraud_percentage))

# shows the minimum number of the step column.
print(df['step'].min())

# shows the values name in the type column.
print(df['type'].unique())

print(df['amount'].max())
print(df['amount'].min())

zero_transaction = df[df['amount'] == 0]
print(len(zero_transaction))

print(zero_transaction)

high_value_transaction = df[df['amount'] >= 10000000]
print(len(high_value_transaction))
print(high_value_transaction)

high_value_fraud = high_value_transaction[high_value_transaction['isFraud'] == 1]
print(high_value_fraud)

# fraud percentage among the transactions whose amount is 10,000,000 or more.
high_value_fraud_percentage = (len(high_value_fraud) / len(high_value_transaction) * 100)
print(high_value_fraud_percentage)

fraud_with_high_value_percentage = (len(high_value_fraud) / len(new_fraud_df) * 100)
print(fraud_with_high_value_percentage)

# shows the value names in the Amount Category column
print(df['Amount Category'].unique())

print('-------------------------------------------------')

# shows the mean, median and skewness of the 'amount' column
print(df['amount'].mean())
print(df['amount'].median())
print(df['amount'].skew())

# shows the frequency distribution of the 'amount' column to represent its skewness.
plt.hist(df['amount'])
plt.title('Histogram of amount')
plt.xlabel('Amount')
plt.ylabel('Frequency')
plt.show()

# shows the mode of the 'type' column
print(df['type'].mode())

print('-------------------------------------------------')

# shows the fraud rate of each transaction type.
print(df.groupby('type')['isFraud'].mean() * 100)

print('-------------------------------------------------')

X = np.array(['CASH_IN', 'CASH_OUT', 'DEBIT', 'PAYMENT', 'TRANSFER'])
# these numbers are taken from the result of the groupby() method.
y = np.array([0, 42.099579, 0, 0, 75.552081])

plt.bar(X, y, color='blue')

plt.title('The fraud rate of each transaction type')
plt.xlabel('Transaction type')
plt.ylabel('% Fraud rate')

plt.show()

print('-------------------------------------------------')

print(df.groupby('Amount Category')['isFraud'].mean() * 100)

X = np.array(['Low', 'Medium', 'High'])
y = np.array([10.052448, 31.755078, 90.111643])

plt.bar(X, y, color='green')

plt.title('The fraud rate of each amount category')
plt.xlabel('Amount category')
plt.ylabel('% Fraud rate')

plt.show()

print('----------------------------------')

fraud_first_week = first_week_transactions_without_null[first_week_transactions_without_null['isFraud'] == 1]
fraud_rate_first_week = len(fraud_first_week) / len(first_week_transactions_without_null) * 100
print(fraud_rate_first_week)

fraud_second_week = second_week_transactions_without_null[second_week_transactions_without_null['isFraud'] == 1]
fraud_rate_second_week = len(fraud_second_week) / len(second_week_transactions_without_null) * 100
print(fraud_rate_second_week)

fraud_third_week = third_week_transactions_without_null[third_week_transactions_without_null['isFraud'] == 1]
fraud_rate_third_week = len(fraud_third_week) / len(third_week_transactions_without_null) * 100
print(fraud_rate_third_week)

fraud_fourth_week = remaining_days_transactions_without_null[remaining_days_transactions_without_null['isFraud'] == 1]
fraud_rate_fourth_week = len(fraud_fourth_week) / len(remaining_days_transactions_without_null) * 100
print(fraud_rate_fourth_week)

print('-------------------------------------------')

X = np.array(['First Week', 'Second Week', 'Third Week', 'Remaining_days'])

y = np.array([28.129878239150795, 20.606486359911017, 36.37301423560966, 77.84870730928823])

plt.bar(X, y, color='red')

plt.title('The fraud rate of each period')
plt.xlabel('Period')
plt.ylabel('% Fraud rate')

plt.show()

print('-------------------------------------------')

# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
#
# X = df[['step', 'type', 'amount', 'Amount Category' ]]
# y = df['isFraud']
#
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=50)
# clf = LogisticRegression()
# clf.fit(X_train, y_train)


df['transfer'] = df['type'] == 'TRANSFER'

df['cash out'] = df['type'] == 'CASH_OUT'
print(df.head())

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


X = df[['amount', 'cash out', 'transfer']]
y = df['isFraud']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=50)
clf = LogisticRegression(solver='lbfgs', max_iter=1000)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
print(clf.score(X_test, y_test))

filename = 'model_fraud.sav'
pickle.dump(clf, open(filename, 'wb'))

loaded_model = pickle.load(open(filename, 'rb'))
print(loaded_model.score(X_test, y_test))


# This is the first version of the app that is made based on the tutorial,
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

# app = gr.Interface(fn=fraud,inputs=['number', 'number', gr.Dropdown(label='Transaction_Type', choices=['TRANSFER','CASH_OUT', 'CASH_IN','DEBIT', 'PAYMENT'])],
#                                     outputs=outputs,description='This is a fraud model')


def fraud(amount, NAME):
    cash_out = NAME == 'CASH_OUT'
    transfer = NAME == 'TRANSFER'
    x = np.array([amount, cash_out, transfer])
    prediction = loaded_model.predict(x.reshape(1, -1))
    return prediction


outputs = gr.Textbox()

app = gr.Interface(fn=fraud, inputs=['number', gr.Dropdown(label='Transaction_Type',
                                                           choices=['TRANSFER', 'CASH_OUT', 'CASH_IN', 'DEBIT',
                                                                    'PAYMENT'])],
                   outputs=outputs, description='This is a fraud model')
app.launch(share=True)
