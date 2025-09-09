import random
import time

def roll_dice():
  return random.randint(1,6)

def play_game():
  print("Let's start the game...")
  print("Pls roll the dices.")

  while True:
    dice=input("Roll the dice(start) :")
    if dice=="start":
     x=input("enter a first_player name:")
     first_player = roll_dice()
     y=input("enter a second_player name:")
     second_player = roll_dice()
     print("first player roll the dice:",first_player)
     print("second player roll the dice:",second_player)
     if first_player>second_player:
       time.sleep(2)
       print(f"first player {x} wins..")
     elif second_player>first_player:
       print(f"second player {y} wins..")
       time.sleep(2)
     else:
       print("All players are in same path.. ")
       time.sleep(2)
     play_oncemore=input("play oncemore...(yes/no):")
     if play_oncemore.lower()!="yes":
        break
     time.sleep(1)
     print("Thanks for playing......")
    else:
     print("enter start :")
  print("\n Thank you for playing the game")