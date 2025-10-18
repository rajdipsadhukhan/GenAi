import pandas as pd
df = pd.read_csv("titanic-parquet.csv")
print("Displaying the info of the dataset")
print(df.info())