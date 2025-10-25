import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_choice = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors. ")
computer = [f"{rock}", f"{paper}", f"{scissors}"]
computer_choice = random.choice(computer)
if game_choice == "0":
    print(f"You chose\n{rock}\nComputer chose:")
    print(computer_choice)
    if computer_choice == f"{rock}":
        print("Draw")
    elif computer_choice == f"{paper}":
        print("You lose")
    elif computer_choice == f"{scissors}":
        print("You win")
elif game_choice == "1":
    print(f"You chose\n{paper}\nComputer chose:")
    print(computer_choice)
    if computer_choice == f"{paper}":
        print("Draw")
    elif computer_choice == f"{scissors}":
        print("You lose")
    elif computer_choice == f"{rock}":
        print("You win")
elif game_choice == "2":
    print(f"You chose\n{scissors}\nComputer chose:")
    print(computer_choice)
    if computer_choice == f"{scissors}":
        print("Draw")
    elif computer_choice == f"{rock}":
        print("You lose")
    elif computer_choice == f"{paper}":
        print("You win")
else:
    print("Please type in the correct input")


