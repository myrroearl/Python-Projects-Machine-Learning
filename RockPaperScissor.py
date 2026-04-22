import random

rand = random.randint(0,2)
ai = ["Rock", "Paper", "Scissor"]
computer = ai[rand]

print("ROCK PAPER SCISSOR GAME\n")
print("   [1] ROCK")
print("   [2] PAPER")
print("   [1] SCISSOR\n")

choice = int(input("Enter your choice: "))

#MYRRO POGI

print()
if choice == 1:
    player = "Rock"
elif choice == 2:
    player = "Paper"
elif choice == 3:
    player = "Scissor"
else:
    print("Invalid")


print("Player: " + player)
print("Computer: " + computer)
print()

if player == "Rock" and computer == "Paper":
    print("YOU LOSE")
elif player == "Rock" and computer == "Scissor":
    print("YOU WIN")
elif player == "Paper" and computer == "Rock":
    print("YOU WIN")
elif player == "Paper" and computer == "Scissor":
    print("YOU LOSE")
elif player == "Scissor" and computer == "Rock":
    print("YOU LOSE")
elif player == "Scissor" and computer == "Paper":
    print("YOU WIN")
else:
    print("DRAW")