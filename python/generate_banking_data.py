
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

random.seed(42)
np.random.seed(42)

# ---------------- BRANCH DATA ----------------

branch_names = [
    "Central Bank Branch", "Green Valley Branch",
    "City Square Branch", "Lake View Branch",
    "Metro Branch", "Sunrise Branch",
    "Park Street Branch", "Tech Park Branch",
    "North Gate Branch", "South Gate Branch",
    "East Point Branch", "West End Branch",
    "Royal Branch", "Garden Branch",
    "Airport Branch", "Market Branch",
    "Hill View Branch", "River Side Branch",
    "Business Hub Branch", "Main Road Branch"
]

cities = [
    "Hyderabad", "Bangalore", "Chennai", "Mumbai",
    "Delhi", "Pune", "Kolkata", "Jaipur",
    "Lucknow", "Ahmedabad", "Kochi", "Indore",
    "Bhopal", "Nagpur", "Surat", "Patna",
    "Visakhapatnam", "Coimbatore", "Mysore", "Noida"
]

regions = [
    "South", "South", "South", "West",
    "North", "West", "East", "North",
    "North", "West", "South", "Central",
    "Central", "Central", "West", "East",
    "South", "South", "South", "North"
]

branch_data = []

for i in range(20):
    branch_data.append({
        "Branch_ID": f"BR{i+1:03d}",
        "Branch_Name": branch_names[i],
        "City": cities[i],
        "Region": regions[i]
    })

branch_df = pd.DataFrame(branch_data)

# ---------------- CUSTOMER DATA ----------------

first_names = [
    "Aarav", "Priya", "Rahul", "Sneha", "Arjun",
    "Ananya", "Kiran", "Divya", "Rohan", "Meera",
    "Vikram", "Pooja", "Sanjay", "Neha", "Varun"
]

last_names = [
    "Sharma", "Reddy", "Kumar", "Patel", "Verma",
    "Rao", "Singh", "Gupta", "Mehta", "Nair"
]

employment_types = [
    "Salaried", "Self-Employed", "Business", "Government"
]

customer_data = []
customer_branch_map = {}

for i in range(500):
    customer_id = f"CUST{i+1:04d}"
    branch = random.choice(branch_data)

    customer_name = (
        random.choice(first_names) + " " +
        random.choice(last_names)
    )

    age = random.randint(21, 65)
    monthly_income = random.randint(20000, 200000)
    employment = random.choice(employment_types)
    city = branch["City"]

    customer_branch_map[customer_id] = branch["Branch_ID"]

    customer_data.append({
        "Customer_ID": customer_id,
        "Customer_Name": customer_name,
        "Age": age,
        "Employment_Type": employment,
        "Monthly_Income": monthly_income,
        "City": city,
        "Branch_ID": branch["Branch_ID"]
    })

# Introduce missing values
customer_data[2]["Monthly_Income"] = None
customer_data[3]["Employment_Type"] = None
customer_data[4]["City"] = None

# Invalid age
customer_data[5]["Age"] = 150

# Unusual income
customer_data[6]["Monthly_Income"] = -5000

# Inconsistent labels
customer_data[7]["City"] = "hyderabad"
customer_data[8]["Employment_Type"] = "salaried"

# Duplicate customer record
duplicate_customer = customer_data[0].copy()
customer_data.append(duplicate_customer)

customer_df = pd.DataFrame(customer_data)

# ---------------- LOAN DATA ----------------

loan_types = ["Personal", "Home", "Vehicle"]

loan_statuses = [
    "Approved", "Rejected", "Pending",
    "approved", "REJECTED ", " pending"
]

loan_data = []
approved_loans = []

for i in range(700):
    loan_id = f"LN{i+1:04d}"

    customer_id = str(np.random.choice(
        list(customer_branch_map.keys())
    ))

    branch_id = customer_branch_map[customer_id]
    loan_type = random.choice(loan_types)

    if loan_type == "Personal":
        loan_amount = random.randint(50000, 500000)
    elif loan_type == "Home":
        loan_amount = random.randint(1000000, 5000000)
    else:
        loan_amount = random.randint(200000, 1500000)

    interest_rate = round(random.uniform(8, 15), 2)
    tenure = random.choice([12, 24, 36, 60, 120, 180])

    emi = (
        loan_amount *
        (1 + (interest_rate / 100) * (tenure / 12))
    ) / tenure

    loan_status = random.choice(loan_statuses)

    application_date = datetime(2023, 1, 1) + timedelta(
        days=random.randint(0, 1000)
    )

    # Unusual loan amount
    if i == 2:
        loan_amount = 99999999

    # Missing interest rate
    if i == 3:
        interest_rate_value = None
    else:
        interest_rate_value = interest_rate

    # Uniform date format: DD/MM/YYYY
    application_date_text = application_date.strftime("%d/%m/%Y")

    loan_data.append({
        "Loan_ID": loan_id,
        "Customer_ID": customer_id,
        "Loan_Type": loan_type,
        "Loan_Amount": loan_amount,
        "Interest_Rate": interest_rate_value,
        "Loan_Tenure_Months": tenure,
        "EMI_Amount": round(emi, 2),
        "Application_Date": application_date_text,
        "Loan_Status": loan_status,
        "Branch_ID": branch_id
    })

    # Keep approved loans for repayment generation
    if loan_status.strip().lower() == "approved":
        approved_loans.append({
            "Loan_ID": loan_id,
            "EMI_Amount": round(emi, 2),
            "Application_Date": application_date
        })

loan_df = pd.DataFrame(loan_data)

# ---------------- REPAYMENT DATA ----------------

repayment_data = []

for i in range(3000):
    repayment_id = f"RP{i+1:05d}"

    loan = random.choice(approved_loans)

    loan_id = loan["Loan_ID"]
    amount_due = loan["EMI_Amount"]

    due_date = loan["Application_Date"] + timedelta(
        days=30 * (i % 12 + 1)
    )

    payment_type = random.choice([
        "Full", "Full", "Full", "Partial", "Unpaid"
    ])

    if payment_type == "Full":
        amount_paid = amount_due

        payment_date = due_date + timedelta(
            days=random.randint(-5, 20)
        )

        payment_status = random.choice([
            "Paid", "paid ", "PAID"
        ])

    elif payment_type == "Partial":
        amount_paid = round(
            amount_due * random.uniform(0.2, 0.8), 2
        )

        payment_date = due_date + timedelta(
            days=random.randint(0, 30)
        )

        payment_status = "PARTIAL"

    else:
        amount_paid = 0
        payment_date = None

        payment_status = random.choice([
            "Pending", "Overdue", "pending "
        ])

    # Uniform date format: DD/MM/YYYY
    due_date_text = due_date.strftime("%d/%m/%Y")

    if payment_date is None:
        payment_date_text = None
    else:
        payment_date_text = payment_date.strftime("%d/%m/%Y")

    repayment_data.append({
        "Repayment_ID": repayment_id,
        "Loan_ID": loan_id,
        "Due_Date": due_date_text,
        "Payment_Date": payment_date_text,
        "Amount_Due": round(amount_due, 2),
        "Amount_Paid": amount_paid,
        "Payment_Status": payment_status
    })

# Introduce unusual repayment values
repayment_data[0]["Amount_Paid"] = -500

repayment_data[1]["Amount_Paid"] = (
    repayment_data[1]["Amount_Due"] + 10000
)

repayment_df = pd.DataFrame(repayment_data)

# ---------------- EXPORT TO EXCEL ----------------

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

excel_folder = os.path.join(project_folder, "Excel")

os.makedirs(excel_folder, exist_ok=True)

file_path = os.path.join(
    excel_folder,
    "Banking_Risk_Analysis_Raw.xlsx"
)

with pd.ExcelWriter(file_path, engine="openpyxl") as writer:

    customer_df.to_excel(
        writer,
        sheet_name="Customer_Details",
        index=False
    )

    loan_df.to_excel(
        writer,
        sheet_name="Loan_Applications",
        index=False
    )

    repayment_df.to_excel(
        writer,
        sheet_name="Repayment_History",
        index=False
    )

    branch_df.to_excel(
        writer,
        sheet_name="Branch_Details",
        index=False
    )

print("BANKING RISK ANALYTICS DATA GENERATION COMPLETED")
print("Customers:", len(customer_df))
print("Loans:", len(loan_df))
print("Repayments:", len(repayment_df))
print("Branches:", len(branch_df))

print("\nExcel workbook created successfully!")
print(file_path)

print("\nIntentional data-quality issues:")
print("1. Duplicate Customer_ID")
print("2. Missing customer information")
print("3. Invalid customer age")
print("4. Negative monthly income")
print("5. Inconsistent city and employment labels")
print("6. Unusual loan amount")
print("7. Missing interest rate")
print("8. Inconsistent loan and repayment status labels")
print("9. Unusual repayment amounts")
