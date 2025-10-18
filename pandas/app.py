import pandas as pd
#read data from a csv or excel file into a dataframe

df = pd.read_csv("titanic-parquet.csv",encoding="latin1")
print(df)