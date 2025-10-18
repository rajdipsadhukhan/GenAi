import pandas as pd
data = {
    "name":["raj","kaju","raju","Subhu","som",],
    "age":[10,20,30,40,50],
    "salary":[10000,20000,30000,40000,50000],
    "performance-score":[90,80,78,99,92]
}
df = pd.DataFrame(data)
print("sample dataset")
print(df)
print("descriptive statistics")
print(df.describe())