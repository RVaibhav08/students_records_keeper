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

#database = adding_entries(database)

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

#database = cleaning_data(database)
#print(database)



#creaitng stats displaying fucntions

'''
def final_grades_of_indivisual_student(roll_number):

final_grades_of_indivisual_student(1018)
'''
#indivisual focused


def getting_entry_of_indivisuals(roll_number):
    row = database.loc[database["roll_number"] == roll_number]
    print(row)

def getting_average_score_of_indivisual_studnet(roll_number):
    row = database.loc[database["roll_number"] == roll_number]
    average = (row["grade_1"].tolist()[0] + row["grade_2"].tolist()[0] + row["grade_3"].tolist()[0]) / 3
    print("\n The average score of student with roll number", roll_number, "is given below")
    print(average)


def getting_average_score_of_grade(grade_number):
    average = database[grade_number].mean()
    print("\n The average score of", grade_number, "is given below")
    print(average)



#collective focused
def getting_average_score_of_all_students():
    average = (database["grade_1"].mean() + database["grade_2"].mean() + database["grade_3"].mean()) / 3
    print("\n The average score of all students is given below")
    print(average)

def which_student_has_highest_score_in_grade(grade_number):
    row = database.loc[database[grade_number] == database[grade_number].max()]
    print("\n The student with highest score in", grade_number, "is given below")
    print(row["student_name"].tolist()[0], "with roll number", row["roll_number"].tolist()[0], "has scored", row[grade_number].tolist()[0])

def which_student_has_lowest_score_in_grade(grade_number):
    row = database.loc[database[grade_number] == database[grade_number].min()]
    print("\n The student with lowest score in", grade_number, "is given below")
    print(row["student_name"].tolist()[0], "with roll number", row["roll_number"].tolist()[0], "has scored", row[grade_number].tolist()[0])

def which_student_needs_help():
    average_of_student_1 = (database["grade_1"].mean() + database["grade_2"].mean() + database["grade_3"].mean()) / 3
    average_of_student_2 = (database["grade_1"].mean() + database["grade_2"].mean() + database["grade_3"].mean()) / 3
    average_of_student_3 = (database["grade_1"].mean() + database["grade_2"].mean() + database["grade_3"].mean()) / 3

    if average_of_student_1 < average_of_student_2 and average_of_student_1 < average_of_student_3:
        print("\n The student with roll number", database["roll_number"].tolist()[0], "needs help")
    elif average_of_student_2 < average_of_student_1 and average_of_student_2 < average_of_student_3:
        print("\n The student with roll number", database["roll_number"].tolist()[1], "needs help")
    else:
        print("\n The student with roll number", database["roll_number"].tolist()[2], "needs help")



#clearing the data
cleaning_data(database)
    

#creating user interface
while True:
    print("WELCOME TO THE STUDENTS REOCRD'S KEEPER APPLICATION")
    print("WE ARE OBJECTED TOWARDS PROVIDING DATA-ANALYSIS OF THE STUDENT'S GRADES RECORDS")

    print("\n Please select the option you want to perform")
    print("1. Get entry of an individual student")
    print("2. Get average score of an individual student")
    print("3. Get average score of a specific grade")
    print("4. Get average score of all students")
    print("5. Get student with highest score in a specific grade")
    print("6. Get student with lowest score in a specific grade")
    print("7. Get student who needs help")
    print("8. Add new entry")
    print("9. Clean the data")
    print("10. Exit")

    user_input = int(input("\n Enter your choice: "))

    if user_input == 1:
        roll_number = int(input("Enter the roll number of the student: "))
        getting_entry_of_indivisuals(roll_number)
    elif user_input == 2:
        roll_number = int(input("Enter the roll number of the student: "))
        getting_average_score_of_indivisual_studnet(roll_number)
    elif user_input == 3:
        grade_number = input("Enter the grade number (grade_1, grade_2, grade_3): ")
        getting_average_score_of_grade(grade_number)
    elif user_input == 4:
        getting_average_score_of_all_students()
    elif user_input == 5:
        grade_number = input("Enter the grade number (grade_1, grade_2, grade_3): ")
        which_student_has_highest_score_in_grade(grade_number)
    elif user_input == 6:
        grade_number = input("Enter the grade number (grade_1, grade_2, grade_3): ")
        which_student_has_lowest_score_in_grade(grade_number)
    elif user_input == 7:
        which_student_needs_help()
    elif user_input == 8:
        database = adding_entries(database)
        database.to_csv("database.csv", index = False)
        cleaning_data(database)
    elif user_input == 9:
        database = cleaning_data(database)
        database.to_csv("database.csv", index = False)
    elif user_input == 10:
        print("Exiting the application. Goodbye!")
        break

print(database)

cleaning_data(database)