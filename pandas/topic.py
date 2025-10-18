"""How big your dataset and what are the names of the column"""
import pandas as pd
data = {
    "name":["raj","kaju","raju","Subhu","som",],
    "age":[10,20,30,40,50],
    "salary":[10000,20000,30000,40000,50000],
    "performance-score":[90,80,78,99,92]
}
df = pd.DataFrame(data)
print(df)
print(df.shape)
print(df.columns)
subset = df[["name","salary"]]
print(subset)
low_salary = df[df["salary"]<30000]
print(low_salary)
filtered =df[(df["salary"]>30000)&(df["age"]>40)]
print(filtered)