import random


rock = ("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")

paper = ("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")

scissors = ("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")

game_images = [rock, paper, scissors]

players_choice = int(input("What do you choose? Tupe 0 for Rock, 1 for Paper or 2 for Scissors\n"))

if players_choice >= 3 or players_choice < 0:
        print("You typed an invalid answer. You lose")

else:
    print(game_images[players_choice])

    computer_choice = random.randint(0, 2)
    print(f"Computer choice: {computer_choice}")
    print(game_images[computer_choice])

    if players_choice == 0 and computer_choice == 2:
        print(f"Computer choice: {computer_choice}")
        print("You win!")
    elif (players_choice > computer_choice):
        print("You win")
    elif players_choice == computer_choice:
        print("It's a draw!")
    elif players_choice == 0 and computer_choice == 2:
        print("You lose")
    elif players_choice < computer_choice:
        print("You lose")



    