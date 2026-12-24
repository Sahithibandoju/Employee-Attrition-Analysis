
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

df = pd.read_csv("output/employee_attrition_cleaned.csv")

total_employees = len(df)
employees_left = (df["Attrition"] == "Yes").sum()
attrition_rate = employees_left / total_employees * 100

department_rate = (
    df.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

overtime_rate = (
    df.groupby("OverTime")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)


prs = Presentation()

def add_slide(title, content):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title

    text_frame = slide.placeholders[1].text_frame
    text_frame.clear()

    for index, line in enumerate(content):
        paragraph = (
            text_frame.paragraphs[0]
            if index == 0
            else text_frame.add_paragraph()
        )
        paragraph.text = line
        paragraph.font.size = Pt(22)

slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Employee Attrition Analysis"
slide.placeholders[1].text = "Employee Attrition & Workplace Analytics"

add_slide("Project Introduction", [
    "Analyse employee attrition patterns.",
    "Identify workplace factors associated with attrition.",
    "Support HR decision-making using data."
])


add_slide("Dataset Overview", [
    f"Total Employees: {total_employees}",
    "Total Columns: 35",
    "Dataset: IBM HR Analytics Employee Attrition",
    "Tools: Python, Pandas, Matplotlib and Seaborn"
])


add_slide("Overall Attrition Analysis", [
    f"Employees Who Left: {employees_left}",
    f"Employees Who Stayed: {total_employees - employees_left}",
    f"Overall Attrition Rate: {attrition_rate:.2f}%"
])

add_slide("Department-wise Attrition", [
    f"{department}: {rate:.2f}%"
    for department, rate in department_rate.items()
])

add_slide("Overtime Analysis", [
    f"Overtime {category}: {rate:.2f}%"
    for category, rate in overtime_rate.items()
])


add_slide("Key Business Insights", [
    "Attrition differs across departments.",
    "Overtime status is associated with different attrition rates.",
    "Salary and job satisfaction are useful areas to investigate.",
    "Work-life balance deserves attention."
])


add_slide("Recommendations & Conclusion", [
    "Monitor employee attrition regularly.",
    "Review overtime and workload practices.",
    "Improve employee satisfaction.",
    "Provide career development opportunities.",
    "Use data-driven HR retention strategies."
])


for slide in prs.slides:
    for shape in slide.shapes:
        if shape.has_text_frame:
            for paragraph in shape.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.color.rgb = RGBColor(31, 78, 121)

prs.save("reports/Employee_Attrition_Analysis_Presentation.pptx")

print("PowerPoint presentation created successfully!")
