'''
1 for rock
0 for paper
-1 for scissors

'''
import random

num = random.choice([1, 0, -1])
print(num)


computer = num
youStr = input("Pick your move : ")
youDict = {"r" : 1, "p": 0, "s" : -1}

you = youDict[youStr]
if (computer == you):
    print("Draw")

else:
    if(computer == 1 and you == 0):
        print("You win")

    elif(computer == 1 and you == -1):
        print("You Loose")

    elif(computer == -1 and you == 1):
        print("You Won")

    elif(computer == -1 and you == 0):
        print("You Loose")
    elif(computer == 0 and you == 1):
        print("You lose")

    elif(computer == 0 and you == -1):
        print("You Win")
    else: print("Somnthing went Worng")