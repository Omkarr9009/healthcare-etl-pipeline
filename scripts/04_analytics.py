import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# Connect to database
engine = create_engine("sqlite:///database/healthcare.db")
print("✅ Connected to database\n")

# ── QUERY 1 — Avg Billing by Disease
q1 = pd.read_sql("""
    SELECT d.medical_condition, 
           ROUND(AVG(f.billing_amount), 2) as avg_billing,
           COUNT(*) as total_patients
    FROM fact_admissions f
    JOIN dim_disease d ON f.disease_id = d.disease_id
    GROUP BY d.medical_condition
    ORDER BY avg_billing DESC
""", engine)
print("1. Avg Billing by Disease:")
print(q1)

# ── QUERY 2 — Admissions by Year
q2 = pd.read_sql("""
    SELECT dt.year, COUNT(*) as total_admissions
    FROM fact_admissions f
    JOIN dim_date dt ON f.date_id = dt.date_id
    GROUP BY dt.year
    ORDER BY dt.year
""", engine)
print("\n2. Admissions by Year:")
print(q2)

# ── QUERY 3 — Avg Length of Stay by Disease
q3 = pd.read_sql("""
    SELECT d.medical_condition,
           ROUND(AVG(f.length_of_stay), 1) as avg_stay_days
    FROM fact_admissions f
    JOIN dim_disease d ON f.disease_id = d.disease_id
    GROUP BY d.medical_condition
    ORDER BY avg_stay_days DESC
""", engine)
print("\n3. Avg Length of Stay by Disease:")
print(q3)

# ── QUERY 4 — Admission Type Breakdown
q4 = pd.read_sql("""
    SELECT admission_type, COUNT(*) as total,
           ROUND(AVG(billing_amount), 2) as avg_billing
    FROM fact_admissions
    GROUP BY admission_type
    ORDER BY total DESC
""", engine)
print("\n4. Admission Type Breakdown:")
print(q4)

# ── QUERY 5 — Test Results Distribution
q5 = pd.read_sql("""
    SELECT test_results, COUNT(*) as total
    FROM fact_admissions
    GROUP BY test_results
    ORDER BY total DESC
""", engine)
print("\n5. Test Results Distribution:")
print(q5)

# ── CHARTS
sns.set_theme(style="darkgrid")

fig, axes = plt.subplots(2, 2, figsize=(18, 14))
fig.suptitle("Healthcare Pipeline - Analytics Dashboard",
             fontsize=16, fontweight="bold")
fig.subplots_adjust(hspace=0.6, wspace=0.35)

# Chart 1 - Avg Billing by Disease
axes[0, 0].bar(q1["medical_condition"], q1["avg_billing"], color="steelblue")
axes[0, 0].set_title("Avg Billing Amount by Disease", fontsize=11, pad=12)
axes[0, 0].set_xlabel("Disease")
axes[0, 0].set_ylabel("Avg Billing (USD)")
axes[0, 0].tick_params(axis="x", rotation=40)

# Chart 2 - Admissions by Year
axes[0, 1].plot(q2["year"], q2["total_admissions"],
                marker="o", color="green", linewidth=2)
axes[0, 1].set_title("Total Admissions by Year", fontsize=11, pad=12)
axes[0, 1].set_xlabel("Year")
axes[0, 1].set_ylabel("Total Admissions")

# Chart 3 - Avg Length of Stay
axes[1, 0].barh(q3["medical_condition"], q3["avg_stay_days"], color="coral")
axes[1, 0].set_title("Avg Length of Stay by Disease (Days)", fontsize=11, pad=12)
axes[1, 0].set_xlabel("Avg Days")
axes[1, 0].set_ylabel("Disease")

# Chart 4 - Test Results Pie
axes[1, 1].pie(q5["total"], labels=q5["test_results"],
               autopct="%1.1f%%",
               colors=["#66b3ff", "#ff9999", "#99ff99"],
               pctdistance=0.6,
               labeldistance=1.2,
               wedgeprops={"edgecolor": "white", "linewidth": 2})
axes[1, 1].set_title("Test Results Distribution", fontsize=11, pad=12)

plt.savefig("output/charts/healthcare_dashboard.png",
            dpi=150, bbox_inches="tight")
plt.show()
print("\n✅ Dashboard saved to output/charts/healthcare_dashboard.png")