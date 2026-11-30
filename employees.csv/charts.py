import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("employees.csv")


avg_salary = df.groupby("department")["salary"].mean()


plt.figure()
bars = plt.bar(avg_salary.index, avg_salary.values)


plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.bar_label(bars)
plt.show()


plt.figure()
plt.hist(df["salary"], bins=5)


plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()


plt.figure()


for department in df["department"].unique():
    dept_data = df[df["department"] == department]


    plt.scatter(
        dept_data["id"],
        dept_data["salary"],
        label=department
    )


plt.title("ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.show()


monthly_sales = [12000, 15000, 18000, 14000, 20000, 22000]


plt.figure()
plt.plot(monthly_sales, marker="o")


plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()