import pandas as pd
data = {
    "Name" : ["Rajdip","Sneha","Ankur","Dipsikha","Rounak","Anirban","Aishani"] ,
    "Gender" : ["Male","Female","Male","Female","Male","Male","Female"],
    "Passed" : ["yes","no","yes","yes","no","yes","no"]
}
df = pd.DataFrame(data)
df.to_csv("Exam.csv",index=False)