
import pandas as pd


df = pd.read_csv("output/employee_attrition_cleaned.csv")


total_employees = len(df)
employees_left = (df["Attrition"] == "Yes").sum()
attrition_rate = employees_left / total_employees * 100

print("===== EMPLOYEE ATTRITION ANALYSIS =====")
print("Total Employees:", total_employees)
print("Employees Left:", employees_left)
print("Attrition Rate:", round(attrition_rate, 2), "%")


print("\nDepartment-wise Attrition Rate:")

department_rate = (
    df.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

print(department_rate.round(2))


print("\nGender-wise Attrition Rate:")

gender_rate = (
    df.groupby("Gender")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

print(gender_rate.round(2))


print("\nOvertime-wise Attrition Rate:")

overtime_rate = (
    df.groupby("OverTime")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

print(overtime_rate.round(2))


print("\nAverage Monthly Income:")

income = df.groupby("Attrition")["MonthlyIncome"].mean()

print(income.round(2))

print("\nAnalysis completed successfully!")
