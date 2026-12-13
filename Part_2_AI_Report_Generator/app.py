
import streamlit as st
import pandas as pd

from validation import validate_workbook
from analysis import (
    calculate_kpis,
    branch_summary,
    loan_type_summary,
    risk_summary
)
from ai_report import (
    generate_executive_summary,
    answer_manager_question,
    explain_insights
)
from report_builder import build_management_report


# Page configuration
st.set_page_config(
    page_title="Banking Financial Risk Analytics",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Banking & Financial Risk Analytics")
st.caption("AI-Powered Financial Analysis & Report Generator")


# Upload Excel workbook
st.sidebar.header("Upload Financial Workbook")

uploaded_file = st.sidebar.file_uploader(
    "Upload your final Excel workbook",
    type=["xlsx"]
)

if uploaded_file is None:
    st.info("Please upload Banking_Risk_Analysis.xlsx to begin.")
    st.stop()


# Validate workbook
is_valid, result = validate_workbook(uploaded_file)

if not is_valid:
    st.error(f"Workbook Validation Failed: {result}")
    st.stop()

data = result

st.success("Workbook uploaded and validated successfully!")


# Workbook overview
st.header("1. Workbook Overview")

for sheet_name, df in data.items():
    with st.expander(
        f"{sheet_name} — {len(df)} records",
        expanded=False
    ):
        st.dataframe(df.head(5), use_container_width=True)


# Calculate financial analysis using Python
kpis = calculate_kpis(data)

branch_data = branch_summary(data)
loan_type_data = loan_type_summary(data)
risk_data = risk_summary(data)


# Sort summaries to identify actual highest values
branch_data = branch_data.sort_values(
    by="Outstanding_Amount",
    ascending=False
).reset_index(drop=True)

loan_type_data = loan_type_data.sort_values(
    by="Total_Loan_Amount",
    ascending=False
).reset_index(drop=True)


# Prepare AI context
context = {
    "KPIs": kpis,
    "Branch Summary": branch_data.to_dict(orient="records"),
    "Loan Type Summary": loan_type_data.to_dict(orient="records"),
    "Risk Summary": risk_data.to_dict(orient="records")
}


# KPI Dashboard
st.header("2. Financial KPI Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Customers",
    f"{kpis['Total Customers']:,}"
)

col2.metric(
    "Total Loans",
    f"{kpis['Total Loans']:,}"
)

col3.metric(
    "Total Loan Amount",
    f"₹{kpis['Total Loan Amount']:,.2f}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Repayments Received",
    f"₹{kpis['Repayments Received']:,.2f}"
)

col5.metric(
    "Outstanding Amount",
    f"₹{kpis['Outstanding Amount']:,.2f}"
)

col6.metric(
    "Overdue Loans",
    f"{kpis['Overdue Loan Count']:,}"
)

st.metric(
    "Overdue Percentage",
    f"{kpis['Overdue Percentage']:.2f}%"
)


# Financial Analysis
st.header("3. Financial Analysis")

tab1, tab2, tab3 = st.tabs([
    "Branch Summary",
    "Loan Type Summary",
    "Risk Summary"
])

with tab1:
    st.dataframe(branch_data, use_container_width=True)

with tab2:
    st.dataframe(loan_type_data, use_container_width=True)

with tab3:
    st.dataframe(risk_data, use_container_width=True)


# AI Executive Summary
st.header("4. AI Executive Summary")

if st.button("Generate Executive Summary"):
    with st.spinner("AI is preparing the executive summary..."):
        st.session_state["executive_summary"] = (
            generate_executive_summary(context)
        )

if "executive_summary" in st.session_state:
    st.write(st.session_state["executive_summary"])


# Evidence-Based Insights
st.header("5. Evidence-Based Insights")

top_branch = branch_data.iloc[0]
top_loan_type = loan_type_data.iloc[0]

critical_risk = risk_data[
    risk_data["Loan_Risk_Category"] == "Critical Risk"
]

critical_count = (
    int(critical_risk.iloc[0]["Total_Loans"])
    if not critical_risk.empty else 0
)

critical_percentage = (
    critical_count / kpis["Total Loans"] * 100
    if kpis["Total Loans"] > 0 else 0
)

observations = [
    (
        f"{kpis['Overdue Loan Count']} loans are overdue, "
        f"representing {kpis['Overdue Percentage']:.2f}% "
        "of the total loan portfolio."
    ),
    (
        f"{top_branch['Branch_Name']} has the highest "
        f"outstanding amount: "
        f"₹{top_branch['Outstanding_Amount']:,.2f}."
    ),
    (
        f"{top_loan_type['Loan_Type']} loans have the highest "
        f"total loan amount: "
        f"₹{top_loan_type['Total_Loan_Amount']:,.2f}."
    ),
    (
        f"{critical_count} loans are classified as Critical Risk, "
        f"representing {critical_percentage:.2f}% of total loans."
    ),
    (
        f"{top_branch['Branch_Name']} has "
        f"{int(top_branch['Overdue_Loans'])} overdue loans."
    )
]

for number, observation in enumerate(observations, start=1):
    st.write(f"**Observation {number}:** {observation}")


if st.button("Generate AI Insights and Recommendations"):
    with st.spinner("AI is analysing the observations..."):
        st.session_state["insights"] = explain_insights(
            observations,
            context
        )

if "insights" in st.session_state:
    st.write(st.session_state["insights"])


# Manager Q&A
st.header("6. Ask Questions About Financial Data")

sample_questions = [
    "How many customers and loans are in the portfolio?",
    "Which branch has the highest outstanding amount?",
    "Which loan type has the highest loan amount?",
    "How many loans are overdue?",
    "What is the distribution of loan risk categories?",
    "What is the exact mobile number of the bank manager?"
]

selected_question = st.selectbox(
    "Select a sample management question",
    sample_questions
)

custom_question = st.text_input(
    "Or enter your own question"
)

question = custom_question.strip() or selected_question


def get_python_answer(question, context):
    """Answer supported numerical questions using Python results."""

    q = question.lower()

    # Customer and loan counts
    if "customer" in q and "loan" in q:
        return (
            f"The portfolio contains "
            f"{kpis['Total Customers']:,} customers and "
            f"{kpis['Total Loans']:,} loans."
        )

    # Highest outstanding branch
    if "branch" in q and (
        "highest outstanding" in q
        or "highest outstanding amount" in q
    ):
        row = branch_data.iloc[0]

        return (
            f"The branch with the highest outstanding amount is "
            f"{row['Branch_Name']} ({row['Branch_ID']}), "
            f"with ₹{row['Outstanding_Amount']:,.2f} outstanding."
        )

    # Highest loan type
    if "loan type" in q or "loan category" in q:
        row = loan_type_data.iloc[0]

        return (
            f"{row['Loan_Type']} loans have the highest total "
            f"loan amount: ₹{row['Total_Loan_Amount']:,.2f}."
        )

    # Overdue loan count
    if "overdue" in q and (
        "how many" in q or "number" in q or "count" in q
    ):
        return (
            f"There are {kpis['Overdue Loan Count']:,} overdue loans. "
            f"The overdue percentage is "
            f"{kpis['Overdue Percentage']:.2f}%."
        )

    # Risk distribution
    if "risk" in q and (
        "distribution" in q or "category" in q
    ):
        return (
            "Loan risk distribution calculated by Python:\n\n"
            + risk_data.to_string(index=False)
        )

    return None


if st.button("Get AI Answer"):

    with st.spinner("Preparing the answer..."):

        q = question.lower()

        # Reject unsupported personal or confidential information
        unsupported_terms = [
            "mobile number",
            "phone number",
            "email address",
            "password",
            "bank manager contact",
            "manager's contact"
        ]

        if any(term in q for term in unsupported_terms):

            answer = (
                "This information is not available in the uploaded "
                "financial workbook. I cannot determine or invent "
                "the bank manager's personal contact details."
            )

        else:

            # Python answers supported numerical questions
            python_answer = get_python_answer(question, context)

            if python_answer is not None:
                answer = python_answer

            else:
                # AI handles other questions using supplied context
                answer = answer_manager_question(question, context)

        st.session_state["manager_answer"] = answer
        st.session_state["last_question"] = question


if "manager_answer" in st.session_state:
    st.write("**Question:**", st.session_state["last_question"])
    st.write("**Answer:**")
    st.write(st.session_state["manager_answer"])


# Word Management Report
st.header("7. Download Management Report")

if st.button("Generate Word Report"):

    summary = st.session_state.get(
        "executive_summary",
        "Executive summary has not been generated."
    )

    ai_insights = st.session_state.get(
        "insights",
        "AI insights have not been generated."
    )

    report = build_management_report(
        kpis=kpis,
        executive_summary=summary,
        branch_data=branch_data,
        loan_type_data=loan_type_data,
        risk_data=risk_data,
        insights=ai_insights
    )

    st.session_state["word_report"] = report


if "word_report" in st.session_state:
    st.download_button(
        label="Download Word Report",
        data=st.session_state["word_report"],
        file_name="Banking_Management_Report.docx",
        mime=(
            "application/vnd.openxmlformats-officedocument."
            "wordprocessingml.document"
        )
    )
st.divider()
st.caption(
    "AI-generated interpretations are suggestions only. "
    "All financial calculations are performed using Python. "
    "Human review is required before management use."
)
