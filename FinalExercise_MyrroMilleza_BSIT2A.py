import mysql.connector
    
def create_studentrecord():
    connection = mysql.connector.connect(host="localhost", user="root", password="", database="studentrecord")
    cursor = connection.cursor()
    while True:
        studentname = input("Enter your Name: ")
        if studentname.isalpha():
            break
        else:
            print("Student name should only contain alphabetic characters. Please try again.")

    yearandsection = input("Enter your Year & Section: ")

    while True:
        age = input("Enter your Age: ")
        if age.isdigit():
            age = int(age)
            break
        else:
            print("Error: Age must be a valid integer. Please try again.")

    try: 
        insert_query = "INSERT INTO studentinforecord (studentname, yearandsection, age) VALUES (%s, %s, %s)"
        values = (studentname, yearandsection, str(age))
        cursor.execute(insert_query, values)
        connection.commit()
        print("Successfully Recorded!")
    except mysql.connector.Error as error:
        print("Insert Failed! {}". format(error))
    finally:
        print("____________________________")


def read_studentrecords():
    try:
        connection = mysql.connector.connect(host="localhost", user="root", password="", database="studentrecord")
        cursor = connection.cursor()
        query = "SELECT * FROM studentinforecord"
        cursor.execute(query)
        records = cursor.fetchall()
        print("-----------------------------------------------------------")
        print("| Number of records in the table:  {:<22} |".format(cursor.rowcount))
        print("-----------------------------------------------------------")
        for record in records:
            print("-----------------------------------------------------------")
            print("| ID:  {:<50} |".format(record[0]))
            print("| Student Name:  {:<40} |".format(record[1]))
            print("| Year and Section: {:<37} |".format(record[2]))
            print("| Age:  {:<49} |".format(record[3]))
            print("-----------------------------------------------------------")


    except mysql.connector.Error as error:
        print("Error Record! {}".format(error))

    print("____________________________")    

def update_studentrecord():
    try:
        connection = mysql.connector.connect(host="localhost", user="root", password="", database="studentrecord")
        cursor = connection.cursor()

        id = input("\nEnter ID to update: ")
        
        cursor = connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM studentinforecord WHERE id = %s", (id,))
        record_count = cursor.fetchone()[0]
        
        if record_count == 0:
            print("\nStudent with ID {} does not exist.".format(id))
            return  

        newstudentname = input("Enter the new Name: ")
        newyearandsection = input("Enter the new Year and Section: ")
        newage = input("Enter new age: ")


        query = "UPDATE studentinforecord SET studentname = %s, yearandsection = %s, age = %s WHERE id = %s"
        values = (newstudentname, newyearandsection, newage, id)

        cursor = connection.cursor()
        cursor.execute(query, values)
        connection.commit()
        cursor.close()
        print("\nData record updated successfully.")
    except mysql.connector.Error as error:
        print("\nUpdate Data Failed: {}".format(error))
    finally:
        if connection is not None and connection.is_connected():
            connection.close()
            print("____________________________")



def delete_studentrecord(record_id):
    connection = mysql.connector.connect(host="localhost", user="root", password="", database="studentrecord")
    cursor = connection.cursor()
    delete_query = "DELETE FROM studentinforecord WHERE id = %s"
    cursor.execute(delete_query, (record_id,))
    connection.commit()
    cursor.close()

def search_studentrecords(keyword):
    try:
        connection = mysql.connector.connect(host="localhost", user="root", password="", database="studentrecord")
        cursor = connection.cursor()    
        search_query = "SELECT * FROM studentinforecord WHERE ID LIKE %s"
        cursor.execute(search_query, ("%" + keyword + "%",))
        records = cursor.fetchall()

        if not records:
            print("--------------------------------------------------------------------")
            print("| No matching records found for the selected ID number: {:<10} |".format(keyword))
            print("--------------------------------------------------------------------")
        else:
            print("--------------------------------------------------------------------")
            print("| Search Results:                                                  |")
            print("--------------------------------------------------------------------")
        for record in records:
            print("| ID:  {:<59} |".format(record[0]))
            print("| Student Name:  {:<49} |".format(record[1]))
            print("| Year and Section: {:<46} |".format(record[2]))
            print("| Age:  {:<58} |".format(record[3]))
            print("--------------------------------------------------------------------")
    except mysql.connector.Error as error:
        print("Error Searching Records: {}".format(error))
    finally:
        if connection.is_connected():
            print("Successfully Searched")
            print("____________________________")

while True:
    print("____________________________")
    print("|                          |")
    print("|     ENROLLMENT SYSTEM    |")
    print("|__________________________|")
    print("|                          |")
    print("|     [1] Create           |")
    print("|     [2] Read             |")
    print("|     [3] Update           |")
    print("|     [4] Delete           |")
    print("|     [5] Search           |")
    print("|     [6] Exit             |")
    print("|__________________________|")
        
    choice = input("Enter your option: ")
        
    if choice == "1":
        create_studentrecord()
    elif choice == "2":
        read_studentrecords()
    elif choice == "3":
        update_studentrecord()
    elif choice == "4":
        record_id = int(input("Enter the ID of the record to delete: "))
        delete_studentrecord(record_id)
        print("Deleted successfully!")
        print("____________________________")
    elif choice == "5":
        keyword = input("Enter ID: ")
        search_studentrecords(keyword)
    elif choice == "6":
        print("Good bye, thank you!")
        break
    else:
        print("Invalid choice. Try again!")

