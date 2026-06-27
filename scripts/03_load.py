import pandas as pd
from sqlalchemy import create_engine

# Load cleaned data
df = pd.read_csv("data/cleaned_healthcare.csv")
print("Cleaned data loaded:", df.shape)

# Create SQLite database
engine = create_engine("sqlite:///database/healthcare.db")

# ── DIMENSION TABLE 1 — Patients ──────────────────────
dim_patient = df[["name", "age", "gender", "blood_type"]].drop_duplicates().reset_index(drop=True)
dim_patient["patient_id"] = dim_patient.index + 1
print(f"dim_patient rows: {len(dim_patient)}")

# ── DIMENSION TABLE 2 — Disease ───────────────────────
dim_disease = df[["medical_condition"]].drop_duplicates().reset_index(drop=True)
dim_disease["disease_id"] = dim_disease.index + 1
print(f"dim_disease rows: {len(dim_disease)}")

# ── DIMENSION TABLE 3 — Doctor & Hospital ─────────────
dim_doctor = df[["doctor", "hospital"]].drop_duplicates().reset_index(drop=True)
dim_doctor["doctor_id"] = dim_doctor.index + 1
print(f"dim_doctor rows: {len(dim_doctor)}")

# ── DIMENSION TABLE 4 — Date ──────────────────────────
dim_date = df[["date_of_admission"]].drop_duplicates().reset_index(drop=True)
dim_date["date_id"] = dim_date.index + 1
dim_date["month"] = pd.to_datetime(dim_date["date_of_admission"]).dt.month
dim_date["year"] = pd.to_datetime(dim_date["date_of_admission"]).dt.year
dim_date["quarter"] = pd.to_datetime(dim_date["date_of_admission"]).dt.quarter
print(f"dim_date rows: {len(dim_date)}")

# ── FACT TABLE ────────────────────────────────────────
fact = df.merge(dim_patient, on=["name", "age", "gender", "blood_type"])
fact = fact.merge(dim_disease, on=["medical_condition"])
fact = fact.merge(dim_doctor, on=["doctor", "hospital"])
fact = fact.merge(dim_date, on=["date_of_admission"])

fact_admissions = fact[[
    "patient_id", "disease_id", "doctor_id", "date_id",
    "insurance_provider", "billing_amount", "room_number",
    "admission_type", "medication", "test_results", "length_of_stay"
]]
print(f"fact_admissions rows: {len(fact_admissions)}")

# ── LOAD INTO SQLITE ──────────────────────────────────
dim_patient.to_sql("dim_patient", engine, if_exists="replace", index=False)
dim_disease.to_sql("dim_disease", engine, if_exists="replace", index=False)
dim_doctor.to_sql("dim_doctor", engine, if_exists="replace", index=False)
dim_date.to_sql("dim_date", engine, if_exists="replace", index=False)
fact_admissions.to_sql("fact_admissions", engine, if_exists="replace", index=False)

print("\n✅ All tables loaded into database/healthcare.db")
print("\nTables created:")
print("  - dim_patient")
print("  - dim_disease")
print("  - dim_doctor")
print("  - dim_date")
print("  - fact_admissions (Fact Table)")