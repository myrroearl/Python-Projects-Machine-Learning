from matplotlib import pyplot as plt
import numpy as np
import pandas as pd

file = 'FinalExercise4\FinalExercise4.xlsx'

def pieChart():
    #1. Pie Chart
    data = pd.read_excel(file, sheet_name='Cheeses', skiprows=2)
    plt.style.use("fivethirtyeight")

    plt.pie(data['No. of People'], labels=data['Cheese Type'], autopct='%1.1f%%')

    plt.title("Favourite Cheeses Data")
    plt.tight_layout()
    plt.show()


def barGraph():
    #2. Bar Graph
    data = pd.read_excel(file, sheet_name='Chocolates', skiprows=2)
    item = data['Items']

    index = np.arange(len(item))
    width = .15

    plt.bar(index - width, data['UK'], width=width, label='UK')

    plt.bar(index, data['France'], width=width, label='France')

    plt.bar(index + width, data['USA'], width=width, label='USA')

    plt.bar(index + width + width, data['Germany'], width=width, label='Germany')

    plt.legend()
    plt.title('Chocolate Bar Favourites')
    plt.xlabel('Item')
    plt.xticks(fontsize = 7, ticks = index, labels = item)
    plt.tight_layout()
    plt.show()


def lineChart():
    #3. Line Chart
    data = pd.read_excel(file, sheet_name='Weight', skiprows= 1 and 3)
    
    plt.plot(data['Day'], data['Weight (Pounds)'], marker ='o', markerfacecolor = 'red', markersize = 7)

    plt.xlabel('Days')
    plt.ylabel('Pounds')

    plt.title('Weight of Trainer')
    plt.tight_layout()
    plt.show()

def main():
    while True:
        print(" ______________________________________")
        print("|                                      |")
        print("|                 MENU                 |")
        print("|______________________________________|")
        print("|                                      |")
        print("|           [1] Pie Chart              |")
        print("|           [2] Bar Graph              |")
        print("|           [3] Scatter Plot           |")
        print("|           [4] Exit                   |")
        print("|______________________________________|")

        choice = input("Enter your choice: ")

        if choice == '1':
            pieChart()
        elif choice == '2':
            barGraph()
        elif choice == '3':
            lineChart()
        elif choice == '4':
            print("PROGRAM TERMINATED! THANK YOU!")
            break
        else:
            print("Invalid choice. Please enter a valid option.")

if __name__ == "__main__":
    main()