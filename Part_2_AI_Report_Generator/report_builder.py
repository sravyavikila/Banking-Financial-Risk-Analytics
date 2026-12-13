
from docx import Document
from docx.shared import Inches, Pt
from datetime import datetime
from io import BytesIO


def add_table(document, dataframe):
    """Add a Pandas DataFrame as a Word table."""

    if dataframe is None or dataframe.empty:
        document.add_paragraph("No data available.")
        return

    table = document.add_table(
        rows=1,
        cols=len(dataframe.columns)
    )

    table.style = "Table Grid"

    # Header
    header_cells = table.rows[0].cells

    for i, column in enumerate(dataframe.columns):
        header_cells[i].text = str(column)

    # Data rows
    for _, row in dataframe.iterrows():
        cells = table.add_row().cells

        for i, value in enumerate(row):
            if isinstance(value, float):
                cells[i].text = f"{value:,.2f}"
            else:
                cells[i].text = str(value)


def build_management_report(
    kpis,
    executive_summary,
    branch_data,
    loan_type_data,
    risk_data,
    insights
):
    """Create a downloadable Word management report."""

    document = Document()

    # Document formatting
    styles = document.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(10)

    # Cover section
    document.add_heading(
        "BANKING & FINANCIAL RISK ANALYTICS",
        0
    )

    document.add_heading(
        "AI-Powered Financial Analysis & Management Report",
        level=1
    )

    document.add_paragraph(
        f"Generated Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    document.add_paragraph(
        "Data Source: Banking_Risk_Analysis.xlsx"
    )

    document.add_paragraph(
        "Disclaimer: This report uses synthetic training data. "
        "All AI-generated interpretations and recommendations "
        "require human review."
    )

    document.add_page_break()

    # Executive Summary
    document.add_heading("1. Executive Summary", level=1)
    document.add_paragraph(
        str(executive_summary)
        if executive_summary
        else "Executive summary not available."
    )

    # Financial KPIs
    document.add_heading("2. Financial KPI Overview", level=1)

    kpi_table = document.add_table(rows=1, cols=2)
    kpi_table.style = "Table Grid"

    kpi_table.rows[0].cells[0].text = "KPI"
    kpi_table.rows[0].cells[1].text = "Value"

    for key, value in kpis.items():
        cells = kpi_table.add_row().cells
        cells[0].text = str(key)
        cells[1].text = f"{value:,.2f}" if isinstance(
            value, (int, float)
        ) else str(value)

    # Portfolio Overview
    document.add_heading("3. Loan Portfolio Overview", level=1)
    document.add_paragraph(
        "The following table presents loan performance "
        "by loan category."
    )
    add_table(document, loan_type_data)

    # Repayment Performance
    document.add_heading("4. Repayment Performance", level=1)

    document.add_paragraph(
        f"Total repayments received: "
        f"{kpis.get('Repayments Received', 'Not available'):,.2f}"
    )

    document.add_paragraph(
        f"Outstanding amount: "
        f"{kpis.get('Outstanding Amount', 'Not available'):,.2f}"
    )

    document.add_paragraph(
        f"Overdue loan count: "
        f"{kpis.get('Overdue Loan Count', 'Not available')}"
    )

    document.add_paragraph(
        f"Overdue percentage: "
        f"{kpis.get('Overdue Percentage', 'Not available')}%"
    )

    # Branch Performance
    document.add_heading("5. Branch Performance", level=1)
    add_table(document, branch_data)

    # Risk Observations
    document.add_heading("6. Risk Observations", level=1)
    add_table(document, risk_data)

    # AI Insights
    document.add_heading("7. Management Insights and Recommendations", level=1)
    document.add_paragraph(
        str(insights)
        if insights
        else "Insights are not available."
    )

    # Methodology and Limitations
    document.add_heading("8. Methodology and Limitations", level=1)

    document.add_paragraph(
        "Financial KPIs are calculated using Python and Pandas. "
        "Loan-level and repayment-level calculations are performed "
        "separately to avoid double counting."
    )

    document.add_paragraph(
        "Overdue loans are counted using Max_Overdue_Days greater "
        "than zero in the Loan_Applications sheet."
    )

    document.add_paragraph(
        "Risk categories are simplified project indicators and "
        "are not official banking or regulatory risk classifications."
    )

    document.add_paragraph(
        "AI-generated explanations are suggestions for investigation, "
        "not proven causes or automated loan decisions. "
        "A human reviewer must verify this report."
    )

    # Save report in memory
    output = BytesIO()
    document.save(output)
    output.seek(0)

    return output
