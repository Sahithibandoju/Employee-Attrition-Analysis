
import pandas as pd


df = pd.read_csv(
    "dataset/WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

print("Original Dataset Shape:", df.shape)


print("\nMissing Values:")
print(df.isnull().sum().sum())


df = df.drop_duplicates()


df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[18, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-65"]
)


df.to_csv(
    "output/employee_attrition_cleaned.csv",
    index=False
)

print("\nCleaned Dataset Shape:", df.shape)
print("Data cleaning completed successfully!")
