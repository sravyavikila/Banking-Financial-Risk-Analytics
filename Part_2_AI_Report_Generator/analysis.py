
import pandas as pd


def prepare_data(data):
    """Prepare workbook data for KPI calculations."""

    customers = data["Customer_Details"].copy()
    loans = data["Loan_Applications"].copy()
    repayments = data["Repayment_History"].copy()
    branches = data["Branch_Details"].copy()

    # Convert numeric columns safely
    numeric_columns = {
        "Loan_Applications": [
            "Loan_Amount",
            "Outstanding_Amount",
            "Max_Overdue_Days"
        ],
        "Repayment_History": [
            "Amount_Due",
            "Amount_Paid",
            "Overdue_Days"
        ]
    }

    for column in numeric_columns["Loan_Applications"]:
        loans[column] = pd.to_numeric(
            loans[column], errors="coerce"
        ).fillna(0)

    for column in numeric_columns["Repayment_History"]:
        repayments[column] = pd.to_numeric(
            repayments[column], errors="coerce"
        ).fillna(0)

    # Keep one record per loan for loan-level calculations
    loans = loans.drop_duplicates(subset=["Loan_ID"])

    # Keep one record per repayment
    repayments = repayments.drop_duplicates(
        subset=["Repayment_ID"]
    )

    return customers, loans, repayments, branches


def calculate_kpis(data):
    """Calculate overall financial KPIs."""

    customers, loans, repayments, branches = prepare_data(data)

    total_customers = customers["Customer_ID"].nunique()

    total_loans = loans["Loan_ID"].nunique()

    total_loan_amount = loans["Loan_Amount"].sum()

    repayments_received = repayments["Amount_Paid"].sum()

    # Use loan-level outstanding amount to avoid double counting
    outstanding_amount = (
        loans["Outstanding_Amount"].clip(lower=0).sum()
    )

    # A loan is overdue if its maximum overdue days are above zero
    overdue_loans = loans[
        loans["Max_Overdue_Days"] > 0
    ]

    overdue_loan_count = overdue_loans["Loan_ID"].nunique()

    overdue_percentage = (
        overdue_loan_count / total_loans * 100
        if total_loans > 0 else 0
    )

    return {
        "Total Customers": total_customers,
        "Total Loans": total_loans,
        "Total Loan Amount": round(total_loan_amount, 2),
        "Repayments Received": round(repayments_received, 2),
        "Outstanding Amount": round(outstanding_amount, 2),
        "Overdue Loan Count": overdue_loan_count,
        "Overdue Percentage": round(overdue_percentage, 2)
    }


def branch_summary(data):
    """Calculate branch-wise loan and repayment performance."""

    customers, loans, repayments, branches = prepare_data(data)

    # Loan-level branch summary
    loan_summary = loans.groupby("Branch_ID").agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum"),
        Outstanding_Amount=(
            "Outstanding_Amount",
            lambda x: x.clip(lower=0).sum()
        ),
        Overdue_Loans=(
            "Max_Overdue_Days",
            lambda x: (x > 0).sum()
        )
    ).reset_index()

    # Map each repayment to its loan's branch
    loan_branch = loans[["Loan_ID", "Branch_ID"]]

    repayment_data = repayments.merge(
        loan_branch,
        on="Loan_ID",
        how="left"
    )

    repayment_summary = repayment_data.groupby(
        "Branch_ID"
    ).agg(
        Repayments_Received=("Amount_Paid", "sum")
    ).reset_index()

    # Combine summaries and branch names
    result = loan_summary.merge(
        repayment_summary,
        on="Branch_ID",
        how="left"
    )

    result = result.merge(
        branches[["Branch_ID", "Branch_Name"]],
        on="Branch_ID",
        how="left"
    )

    result["Repayments_Received"] = (
        result["Repayments_Received"].fillna(0)
    )

    return result[
        [
            "Branch_ID",
            "Branch_Name",
            "Total_Loans",
            "Total_Loan_Amount",
            "Repayments_Received",
            "Outstanding_Amount",
            "Overdue_Loans"
        ]
    ].sort_values(
        "Outstanding_Amount",
        ascending=False
    )


def loan_type_summary(data):
    """Calculate loan-category performance."""

    customers, loans, repayments, branches = prepare_data(data)

    result = loans.groupby("Loan_Type").agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum"),
        Outstanding_Amount=(
            "Outstanding_Amount",
            lambda x: x.clip(lower=0).sum()
        ),
        Overdue_Loans=(
            "Max_Overdue_Days",
            lambda x: (x > 0).sum()
        )
    ).reset_index()

    return result.sort_values(
        "Total_Loan_Amount",
        ascending=False
    )


def risk_summary(data):
    """Calculate loan risk category distribution."""

    customers, loans, repayments, branches = prepare_data(data)

    result = loans.groupby("Loan_Risk_Category").agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum"),
        Outstanding_Amount=(
            "Outstanding_Amount",
            lambda x: x.clip(lower=0).sum()
        )
    ).reset_index()

    return result
