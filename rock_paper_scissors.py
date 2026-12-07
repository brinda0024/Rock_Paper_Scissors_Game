#rock paper scissors

import random

elements = ["rock", "paper", "scissors"]

user_chance =  3
print(f"You have {user_chance} chances.")
print("Choices: rock, paper, scissors")
win = 0
lose = 0
tie = 0

while user_chance >0:
                  user_choice = input("Enter your choice: ").lower()
                  # selects one of the elements from the list provided
                  selection = random.choice(elements)

                  if selection == "rock" and user_choice == "scissors":
                     user_chance -= 1
                     print(selection)
                     print("You loose..")
                     print(user_chance)
                     lose += 1

                  elif selection =="paper" and user_choice == "rock":
                     user_chance -= 1
                     print(selection)
                     print("you loose..")
                     print(user_chance)
                     lose +=1

                  elif selection == "scissors" and user_choice == "paper":
                     user_chance -= 1
                     print(selection)
                     print("You loose..")
                     print(user_chance)
                     lose += 1

                  elif selection == user_choice:
                     print(selection)
                     print("Tie.")
                     print(user_chance)
                     tie += 1
                  elif user_choice not in elements:
                      print("Please enter a valid option.")

                  else :
                     print(selection)
                     print("you win!!")
                     win += 1


print(f"Total wins: {win}")
print(f"Total lose: {lose}")
print(f"Total tie: {tie}")
print("Thanks for playing!")