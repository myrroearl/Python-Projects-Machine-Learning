import os

def menu():
    print("__________________________________________")
    print("")
    print("             FILE MANIPULATION     ")
    print("__________________________________________")
    print("")
    print("       OPTIONS:")
    print("")
    print("            [r] Read")
    print("            [w] Write")
    print("            [a] Append")
    print("            [e] Exit")
    print("__________________________________________")
    print("")


def readFile():
    filename = input("Enter a file to open: ")
    try:
        file = open(filename, "r")
        print(file.readline())
    except:
        print("")
        print("There is no " + filename + " file in your system")
        print("Write a file first!")


def writeFile():
    filename = input("Enter a file to create: ")
    content = input("Enter content to write: ")

    file = open(filename, "w")
    file.write(content)

    print("Added Successfully")


def appendFile():
    filename = input("Enter a file to append: ")

    if os.path.exists(filename):
        content = input("Enter content to append: ")
        file = open(filename, "a")
        file.write(content)
        print("Appended Successfully")
    else:
        print("")
        print("There is no " + filename + " file in your system")
        print("Write a file first!")
    

def main():
    
    while True:
        menu()
        choice = input("  Please enter your choice: ")
        if choice == "r":
            readFile()
        elif choice == "w":
            writeFile()
        elif choice == "a":
            appendFile()
        elif choice == "e":
            print("Program terminated")
            break
        else:
            print("Invalid Option")

main()