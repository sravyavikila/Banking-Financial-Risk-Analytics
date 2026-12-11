## Data Dictionary
### 1. Customer_Details

| Field Name | Data Type | Description | Allowed Values |
| Customer_ID | String | Unique customer ID | CUST0001 onwards |
| Customer_Name | String | Fictional customer name | Synthetic names |
| Age | Integer | Customer age | 21–65 (raw file may contain invalid values) |
| Employment_Type | String | Employment category | Salaried, Self-Employed, Business, Government |
| Monthly_Income | Numeric | Monthly income | Positive amount in INR |
| City | String | Customer city | Fictional dataset cities |
| Branch_ID | String | Customer branch ID | BR001–BR020 |

### 2. Loan_Applications

| Field Name | Data Type | Description | Allowed Values |
| Loan_ID | String | Unique loan ID | LN0001 onwards |
| Customer_ID | String | Customer reference | Existing Customer_ID |
| Loan_Type | String | Type of loan | Personal, Home, Vehicle |
| Loan_Amount | Numeric | Loan principal | Positive INR amount |
| Interest_Rate | Numeric | Annual interest rate | Percentage |
| Loan_Tenure_Months | Integer | Loan duration | 12, 24, 36, 60, 120, 180 |
| EMI_Amount | Numeric | Monthly instalment | Positive INR amount |
| Application_Date | Date | Application date | Valid date |
| Loan_Status | String | Application status | Approved, Rejected, Pending |
| Branch_ID | String | Branch reference | BR001–BR020 |

### 3. Repayment_History

| Field Name | Data Type | Description | Allowed Values |
| Repayment_ID | String | Unique repayment ID | RP00001 onwards |
| Loan_ID | String | Loan reference | Existing Loan_ID |
| Due_Date | Date | EMI due date | Valid date |
| Payment_Date | Date | Actual payment date | Valid date or blank |
| Amount_Due | Numeric | Scheduled payment | Positive INR amount |
| Amount_Paid | Numeric | Actual payment | Zero or positive INR amount |
| Payment_Status | String | Repayment status | Paid, Pending, Overdue, Partially Paid |

### 4. Branch_Details
| Field Name | Data Type | Description | Allowed Values |
| Branch_ID | String | Unique branch ID | BR001–BR020 |
| Branch_Name | String | Fictional branch name | Synthetic names |
| City | String | Branch location | Dataset cities |
| Region | String | Geographical region | North, South, East, West, Central |

## Primary Keys and Foreign Keys
- Customer_Details: Customer_ID is the primary key.
- Loan_Applications: Loan_ID is the primary key.
- Repayment_History: Repayment_ID is the primary key.
- Branch_Details: Branch_ID is the primary key.

Foreign Keys:
- Loan_Applications.Customer_ID references Customer_Details.Customer_ID.
- Loan_Applications.Branch_ID references Branch_Details.Branch_ID.
- Repayment_History.Loan_ID references Loan_Applications.Loan_ID.
- Customer_Details.Branch_ID references Branch_Details.Branch_ID.

## Synthetic Data Privacy
All customer names, financial values and branch details are fictional. No real customer records, account numbers or confidential banking information are used.
