# Customer Churn Analysis

## Project Overview

This project analyses customer churn using the IBM Telco Customer Churn dataset.

The objective is to identify patterns and customer characteristics associated with churn, helping a business understand why customers leave and where customer retention efforts could be focused.

## Dataset

- **Source:** IBM Telco Customer Churn
- **Total records:** 7,043 customers
- **Total columns:** 21
- **Format:** CSV
- **Target variable:** `Churn`

The dataset contains information about customer demographics, services, contracts, tenure and monthly charges.

## Tools & Technologies

- Python
- Pandas
- Matplotlib
- Seaborn
- VS Code

## Project Structure

```text
customer-churn-analysis/
│
├── data/
│   └── customers.csv
│
├── output/
│   ├── cleaned_customers.csv
│   ├── churn_distribution.png
│   ├── churn_by_contract.png
│   └── churn_by_tenure.png
│
├── probando.py
└── README.md
```

## Data Cleaning

The project includes:

- Loading and exploring the dataset.
- Checking missing values.
- Checking duplicate customer IDs.
- Converting `TotalCharges` into a numeric format.
- Handling missing numeric values.
- Exporting the cleaned dataset.

## Exploratory Data Analysis

The analysis explores:

- Overall customer churn rate.
- Churn by contract type.
- Churn by internet service.
- Average monthly charges by customer status.
- Churn by customer tenure.

## Key Findings

The analysis identified several important patterns:

| Metric | Result |
|---|---:|
| Overall churn rate | 26.54% |
| Month-to-month contract churn | 42.71% |
| One-year contract churn | 11.27% |
| Two-year contract churn | 2.83% |
| Fiber optic churn | 41.89% |
| Average monthly charges (churned customers) | 74.44 |
| Average monthly charges (retained customers) | 61.27 |

### Business Insights

1. Customers with month-to-month contracts have a considerably higher churn rate than customers with longer-term contracts.
2. Fiber optic customers show a higher churn rate than DSL and customers without internet service.
3. Customers in their first year are more likely to leave than long-term customers.
4. Customers who churn have higher average monthly charges than customers who remain.

These findings show associations in the data and do not necessarily establish the
