import pandas as pd

df = pd.read_csv("healthcare_dataset.csv")

# Clean Name and Doctor columns
df['Name'] = df['Name'].str.strip().str.title()
df['Doctor'] = df['Doctor'].str.strip().str.title()

# Clean Hospital column
df['Hospital'] = df['Hospital'].str.strip().str.strip(',')

# Round Billing Amount to 2 decimal places
df['Billing Amount'] = df['Billing Amount'].round(2)

# Convert date columns to datetime
df['Date of Admission'] = pd.to_datetime(df['Date of Admission'])
df['Discharge Date'] = pd.to_datetime(df['Discharge Date'])

df.head()