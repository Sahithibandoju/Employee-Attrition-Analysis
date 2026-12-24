
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

df = pd.read_csv("output/employee_attrition_cleaned.csv")

pdf = SimpleDocTemplate(
    "reports/Employee_Attrition_Analysis_Report.pdf",
    pagesize=A4
)

styles = getSampleStyleSheet()
story = []

story.append(Paragraph(
    "Employee Attrition & Workplace Analytics",
    styles["Title"]
))
story.append(Spacer(1, 20))

story.append(Paragraph("1. Project Introduction", styles["Heading2"]))
story.append(Paragraph(
    "This project analyses employee attrition to understand "
    "workplace factors associated with employees leaving an organisation.",
    styles["BodyText"]
))
story.append(Spacer(1, 15))

story.append(Paragraph("2. Dataset Overview", styles["Heading2"]))

total_employees = len(df)
total_columns = 35
employees_left = (df["Attrition"] == "Yes").sum()
attrition_rate = employees_left / total_employees * 100

data = [
    ["Metric", "Value"],
    ["Total Employees", str(total_employees)],
    ["Total Columns", str(total_columns)],
    ["Employees Left", str(employees_left)],
    ["Attrition Rate", f"{attrition_rate:.2f}%"]
]

table = Table(data, colWidths=[3 * inch, 2 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 1, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 8),
]))

story.append(table)
story.append(Spacer(1, 20))

story.append(Paragraph("3. Department-wise Attrition", styles["Heading2"]))

department_rate = (
    df.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

for department, rate in department_rate.items():
    story.append(Paragraph(
        f"{department}: {rate:.2f}%",
        styles["BodyText"]
    ))

story.append(Spacer(1, 15))

story.append(Paragraph("4. Overtime Analysis", styles["Heading2"]))

overtime_rate = (
    df.groupby("OverTime")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

for category, rate in overtime_rate.items():
    story.append(Paragraph(
        f"Overtime {category}: {rate:.2f}%",
        styles["BodyText"]
    ))

story.append(Spacer(1, 15))

story.append(Paragraph("5. Business Recommendations", styles["Heading2"]))

recommendations = [
    "Monitor employee attrition regularly.",
    "Review workload and overtime practices.",
    "Improve employee satisfaction and work-life balance.",
    "Provide career development opportunities.",
    "Review retention strategies across departments."
]

for item in recommendations:
    story.append(Paragraph("• " + item, styles["BodyText"]))
    story.append(Spacer(1, 5))

story.append(Spacer(1, 15))
story.append(Paragraph("6. Conclusion", styles["Heading2"]))
story.append(Paragraph(
    "This analysis helps organisations understand employee "
    "attrition patterns and identify areas for improving "
    "employee retention.",
    styles["BodyText"]
))

pdf.build(story)

print("PDF report generated successfully!")
