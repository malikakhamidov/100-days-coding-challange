print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/______/
*******************************************************************************
      ''')

print("Welcome to Treasure Island")
print("Your mission is to find the treasure.")
choice_1 = input('You\'re at the cross road. Where do you want to go?'
                 'Type "left" or "right"\n').lower()

if choice_1 == "left":
    choice_2 = input('You\'ve come to a lake. There is an island in the middle of the lake.\nType "wait" to wait for a boat. Type "swim" to swim across\n').lower()

    if choice_2 == "wait":
        print("The boat took you to the island. While exploring, you found a hidden door.")
        choice_3 = input('Type "open" to try to open the door. Type "leave" to leave the island\n').lower()

        if choice_3 == "open":
            print('You found a treasure. Congratulations!')
        else:
            print("You gave up on the treasure and left the island with nothing. Game over")

    else:
        print("You tried to swim, but there were piranha that attacked you. Game over")

else:
    print('You fell from the cliff. Game over')