import pandas as pd

# Load raw data
df = pd.read_csv("data/healthcare_dataset.csv")
print("Raw data shape:", df.shape)

# Fix column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print("Columns fixed:", df.columns.tolist())

# Fix text columns
df["name"] = df["name"].str.strip().str.title()
df["gender"] = df["gender"].str.strip().str.title()
df["medical_condition"] = df["medical_condition"].str.strip().str.title()
df["admission_type"] = df["admission_type"].str.strip().str.title()
df["test_results"] = df["test_results"].str.strip().str.title()
df["medication"] = df["medication"].str.strip().str.title()
df["blood_type"] = df["blood_type"].str.strip()

# Convert date columns
df["date_of_admission"] = pd.to_datetime(df["date_of_admission"])
df["discharge_date"] = pd.to_datetime(df["discharge_date"])

# Add length of stay
df["length_of_stay"] = (df["discharge_date"] - df["date_of_admission"]).dt.days

# Round billing amount
df["billing_amount"] = df["billing_amount"].round(2)

# Remove duplicates
before = len(df)
df = df.drop_duplicates()
print(f"Duplicates removed: {before - len(df)}")

# Preview
print("\nCleaned data shape:", df.shape)
print("\nSample cleaned data:")
print(df.head(3))

# Save cleaned data
df.to_csv("data/cleaned_healthcare.csv", index=False)
print("\n✅ Cleaned data saved to data/cleaned_healthcare.csv")