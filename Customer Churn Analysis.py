
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. SETUP
# ==========================================


output_folder = Path("output")
output_folder.mkdir(exist_ok=True)

df = pd.read_csv("data/customers.csv")

print("\n===== CUSTOMER CHURN ANALYSIS =====")

# ==========================================
# 2. DATASET OVERVIEW
# ==========================================

print("\n===== DATASET PREVIEW =====")
print(df.head())

print("\n===== DATASET INFORMATION =====")
df.info()

print("\n===== DATASET DIMENSIONS =====")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# ==========================================
# 3. DATA CLEANING
# ==========================================

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE CUSTOMERS =====")
print(df["customerID"].duplicated().sum())

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

print("\n===== MISSING TOTAL CHARGES =====")
print(df["TotalCharges"].isnull().sum())

df["TotalCharges"] = df["TotalCharges"].fillna(0)

# Save cleaned dataset
df.to_csv(output_folder / "cleaned_customers.csv", index=False)

# ==========================================
# 4. CHURN ANALYSIS
# ==========================================

print("\n===== eeeeeeeeeCHURN DISTRIBUTION =====")
print(df["Churn"].value_counts())

churn_rate = (df["Churn"] == "Yes").mean() * 100

print(f"\nOverall churn rate: {churn_rate:.2f}%")

# ==========================================
# 5. CHURN BY CONTRACT
# ==========================================

print("\n===== CHURN BY CONTRACT =====")

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

print(contract_churn.round(2))

# ==========================================
# 6. CHURN BY INTERNET SERVICE
# ==========================================

print("\n===== CHURN BY INTERNET SERVICE =====")

internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"],
    normalize="index"
) * 100

print(internet_churn.round(2))

# ==========================================
# 7. MONTHLY CHARGES ANALYSIS
# ==========================================

print("\n===== AVERAGE MONTHLY CHARGES =====")

print(
    df.groupby("Churn")["MonthlyCharges"].mean().round(2)
)

# ==========================================
# 8. TENURE ANALYSIS
# ==========================================

print("\n===== CHURN BY CUSTOMER TENURE =====")

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 months", "13-24 months",
            "25-48 months", "49-72 months"]
)

tenure_churn = pd.crosstab(
    df["TenureGroup"],
    df["Churn"],
    normalize="index"
) * 100

print(tenure_churn.round(2))

# ==========================================
# 9. MONTHLY CHARGES ASSOCIATED WITH CHURN
# ==========================================

churned_customers = df[df["Churn"] == "Yes"]

print("\n===== MONTHLY CHARGES OF CHURNED CUSTOMERS =====")

print(
    "Total monthly charges associated with churned customers:",
    round(churned_customers["MonthlyCharges"].sum(), 2)
)

# ==========================================
# 10. VISUALIZATION 1: CHURN DISTRIBUTION
# ==========================================

sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Churn")

plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(output_folder / "churn_distribution.png")
plt.show()

# ==========================================
# 11. VISUALIZATION 2: CHURN BY CONTRACT
# ==========================================

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Contract",
    hue="Churn"
)

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(output_folder / "churn_by_contract.png")
plt.show()

# ==========================================
# 12. VISUALIZATION 3: CHURN BY TENURE
# ==========================================

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="TenureGroup",
    hue="Churn",
    order=["0-12 months", "13-24 months",
           "25-48 months", "49-72 months"]
)

plt.title("Customer Churn by Tenure")
plt.xlabel("Customer Tenure")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig(output_folder / "churn_by_tenure.png")
plt.show()

# ==========================================
# 13. FINAL MESSAGE
# ==========================================

print("\n===== ANALYSIS COMPLETED =====")
print("Cleaned dataset and charts saved in output/")
