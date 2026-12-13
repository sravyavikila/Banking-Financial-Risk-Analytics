
import pandas as pd

REQUIRED_SHEETS = {
    "Customer_Details": [
        "Customer_ID",
        "Monthly_Income",
        "Branch_ID"
    ],

    "Loan_Applications": [
        "Loan_ID",
        "Customer_ID",
        "Loan_Type",
        "Loan_Amount",
        "Loan_Status",
        "Branch_ID",
        "Outstanding_Amount",
        "Max_Overdue_Days",
        "Loan_Risk_Category"
    ],

    "Repayment_History": [
        "Repayment_ID",
        "Loan_ID",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status",
        "Overdue_Days",
        "Risk_Category"
    ],

    "Branch_Details": [
        "Branch_ID",
        "Branch_Name",
        "City",
        "Region"
    ]
}


def validate_workbook(file):

    try:
        excel = pd.ExcelFile(file)

        # Step 1: Check required sheets
        missing_sheets = [
            sheet for sheet in REQUIRED_SHEETS
            if sheet not in excel.sheet_names
        ]

        if missing_sheets:
            return False, f"Missing sheets: {missing_sheets}"

        data = {}

        # Step 2: Read and validate each sheet
        for sheet, required_columns in REQUIRED_SHEETS.items():

            df = pd.read_excel(excel, sheet_name=sheet)

            # Check empty sheets
            if df.empty:
                return False, f"{sheet} is empty."

            # Check required columns
            missing_columns = [
                col for col in required_columns
                if col not in df.columns
            ]

            if missing_columns:
                return False, (
                    f"{sheet} missing columns: {missing_columns}"
                )

            # Check blank values in important columns
            blank_columns = [
                col for col in required_columns
                if df[col].isna().all()
            ]

            if blank_columns:
                return False, (
                    f"{sheet} has completely blank columns: "
                    f"{blank_columns}"
                )

            data[sheet] = df

        return True, data

    except Exception as e:
        return False, f"Unable to read workbook: {str(e)}"
