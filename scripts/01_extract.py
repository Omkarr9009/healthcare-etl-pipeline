import pandas as pd

df = pd.read_csv("data/healthcare_dataset.csv")

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nNull values:")
print(df.isnull().sum())
print("\nData types:")
print(df.dtypes)