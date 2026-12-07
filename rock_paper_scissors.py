#rock paper scissors

import random

elements = ["rock", "paper", "scissors"]

user_chance =  3
print(f"You have {user_chance} chances.")
print("Choices: rock, paper, scissors")

while user_chance >0:
                  user_choice = input("Enter your choice: ")
                  # selects one of the elements from the list provided
                  selection = random.choice(elements)

                  if selection == "rock" and user_choice == "scissors":
                     user_chance -= 1
                     print(selection)
                     print("You loose..")
                     print(user_chance)

                  elif selection =="paper" and user_choice == "rock":
                     user_chance -= 1
                     print(selection)
                     print("you loose..")
                     print(user_chance)

                  elif selection == "scissors" and user_choice == "paper":
                     user_chance -= 1
                     print(selection)
                     print("You loose..")
                     print(user_chance)

                  elif selection == user_choice:
                     print(selection)
                     print("Tie.")
                     print(user_chance)

                  elif user_choice == " " or user_choice != elements[0] or user_choice != elements[1] or user_choice != elements[2]:
                      print("Please enter a valid option.")

                  else :
                     print(selection)
                     print("you win!!")


print("Thanks for playing!")