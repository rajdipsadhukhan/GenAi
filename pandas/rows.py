import pandas as pd
df = pd.read_csv("titanic-parquet.csv")
print("Display 10 rows of first")
print(df.head(10))

print("Display 10 rows of last")
print(df.tail(10)) 

# df1 = pd.read_csv("output.csv")
# print(df1)
