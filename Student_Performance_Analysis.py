import pandas as pd
import matplotlib.pyplot as plt 
df=pd.read_excel("Student_Performance_Dataset.xlsx")
print(df.head())
print(df.info())
print("\n students in each department:")
print(df["Department"].value_counts())
print("\n Average Total Marks of each department:")
print(df.groupby("Department")
["Total_Marks"].mean())
print("\nNumber of duplicate rows:")
print(df.duplicated().sum())
print("\n Topper Details")
topper=df.loc[df["Total_Marks"].idxmax()]
print(topper)
print("\n Lowest Scoring student")
lowest=df.loc[df["Total_Marks"].idxmin()]
print(lowest)
average_marks = df.groupby("Department")["Total_Marks"].mean()
print(average_marks)
average_marks.plot.bar() 
plt.title("Average Marks By Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.show()
grade_count = df["Grade"].value_counts()

grade_count.plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Grade Distribution")
plt.ylabel("")
plt.show()
df.to_excel("Student_Performance_Cleaned.xlsx",index=False)
print("Cleaned dataset saved ")
print("\nColumn Names:")
print(df.columns)