
def palindrome():
    word = input("Enter a word: ")

    reverse = word[::-1]

    print("\nYou Entered: " + word)
    print("Reverse value: " + reverse + "\n")


    if word == reverse:
        print("Your Word is Palindrome")
    else:
        print("Not Palindrome")

def main():
    palindrome()

main()