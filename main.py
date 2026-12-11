print("WELCOME TO THE STUDENTS REOCRD'S KEEPER APPLICATION")
print("WE ARE OBJECTED TOWARDS PROVIDING DATA-ANALYSIS OF THE STUDENT'S GRADES RECORDS")



import pandas as pd

database = pd.read_csv("database.csv",  skipinitialspace=True)



#print(database)

def adding_entries(database):
    
    #taking inputs
    
    student_name = input("Enter the student's name: ")
    grade_1 = input("Enter grade_1: ")
    grade_2 = input("Enter grade_2: ")
    grade_3 = input("Enter grade_3: ")
    roll_number = int(input("Enter the roll number"))
    
    
    
    new_entry = pd.DataFrame([{
        'student_name' : student_name,
        'grade_1' : grade_1,
        'grade_2' : grade_2,
        'grade_3' : grade_3,
        'roll_number' : roll_number
        }])
    database = pd.concat(
        [database, new_entry],
        ignore_index = True
        )
    return database

database = adding_entries(database)

def cleaning_data(database):
    database = database.sort_values(by="roll_number")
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


