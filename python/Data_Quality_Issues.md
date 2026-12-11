The following issues were intentionally introduced into the raw Excel workbook using Python.

| No. | Dataset | Issue | Example | Why It Matters |
|---|---|---|---|---|
| 1 | Customer_Details | Duplicate Customer_ID | CUST0001 | Can cause duplicate customer counting |
| 2 | Customer_Details | Missing Monthly_Income | Blank value | Affects income analysis |
| 3 | Customer_Details | Missing Employment_Type | Blank value | Affects customer segmentation |
| 4 | Customer_Details | Missing City | Blank value | Affects location analysis |
| 5 | Customer_Details | Invalid Age | 150 | Affects age-group analysis |
| 6 | Customer_Details | Negative Monthly_Income | -5000 | Causes incorrect income calculations |
| 7 | Customer_Details | Inconsistent City | hyderabad | Creates duplicate city categories |
| 8 | Customer_Details | Inconsistent Employment_Type | salaried | Creates inconsistent categories |
| 9 | Loan_Applications | Unusual Loan_Amount | 99999999 | Can distort average loan amounts |
| 10 | Loan_Applications | Missing Interest_Rate | Blank value | Affects interest analysis |
| 11 | Loan_Applications | Inconsistent Application_Date | Different date formats | Can cause date conversion problems |
| 12 | Loan_Applications | Inconsistent Loan_Status | approved, REJECTED | Can cause incorrect status counts |
| 13 | Repayment_History | Inconsistent Due_Date | Different date formats | Can affect overdue calculations |
| 14 | Repayment_History | Inconsistent Payment_Status | paid, PARTIAL, pending | Can cause incorrect repayment classification |
| 15 | Repayment_History | Negative Amount_Paid | -500 | Creates incorrect repayment totals |
| 16 | Repayment_History | Unusually High Amount_Paid | Amount due + 10000 | Distorts repayment analysis |

## Data Cleaning Plan

1. Identify and investigate duplicate customer IDs.
2. Handle missing customer information.
3. Correct invalid age and income values.
4. Standardise city and employment labels.
5. Inspect unusual loan amounts.
6. Handle missing interest rates.
7. Convert date fields into consistent date formats.
8. Standardise loan and repayment status labels.
9. Investigate unusual repayment amounts.
10. Validate all relationships between datasets.

## Important Note

The issues are intentionally introduced for training and learning purposes.

The original raw workbook will be preserved. Corrections will be performed in Microsoft Excel, and the cleaned workbook will be saved separately.
