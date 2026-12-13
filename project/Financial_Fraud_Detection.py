import pandas as pd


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

# discovers the fraud rows
fraud_rows = df[df['isFraud'] == 1]
print(fraud_rows.shape)
print(len(fraud_rows))


fraud_rows_without_null = fraud_rows.dropna()
print(fraud_rows_without_null.shape)
print(len(fraud_rows_without_null))

print('---------------------------------')

fraud_rows_with_null = (len(fraud_rows) - len(fraud_rows_without_null))
print(fraud_rows_with_null)

print('_________________________________')

print((fraud_rows_with_null / len(fraud_rows) * 100))

print('---------------------------------')

# discovers the genuine rows
genuine_rows =df[df['isFraud'] == 0]
print(genuine_rows.shape)
print(len(genuine_rows))


genuine_rows_without_null=genuine_rows.dropna()
print(genuine_rows_without_null.shape)
print(len(genuine_rows_without_null))

print('-----------------------------------')

genuine_rows_with_null = (len(genuine_rows) - len(genuine_rows_without_null))
print(genuine_rows_with_null)

print("----------------------------------")

print((genuine_rows_with_null / len(genuine_rows) * 100))
















