print("WELCOME TO THE STUDENTS REOCRD'S KEEPER APPLICATION")
print("WE ARE OBJECTED TOWARDS PROVIDING DATA-ANALYSIS OF THE STUDENT'S GRADES RECORDS")



import pandas as pd

database = pd.read_csv("database.csv",  skipinitialspace=True)



#print(database)


def cleaning_data(database):
    database = database.drop_duplicates(subset = ["roll_number"], keep="last")
    database = database.reset_index(drop=True)
    i = 0
    while i < len(database["index"]):
        database.loc[i, "index"] = i+1
        i +=1
    database.to_csv("database.csv", index = False)
    return database

database = cleaning_data(database)
print(database)


