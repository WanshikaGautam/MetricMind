import pandas as pd

# Load Excel dataset
df = pd.read_excel("data/Online Retail.xlsx")

# Show first 5 rows
print(df.head())

# Show dataset information
print(df.info())

# Remove missing values
df.dropna(inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Convert InvoiceDate column into datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Create TotalPrice column
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

# Save cleaned dataset
df.to_csv("data/cleaned_data.csv", index=False)

print("Data preprocessing completed successfully!")