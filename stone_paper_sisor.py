import random

'''
MY FIRST PYTHON PROJECT
stone = 1
paper = 2 
scissor = 3
'''

computer = random.choice([1,2,3])

yourstr = input("Enter your choice: ")

your_dict = {1:"stone", 2:"paper", 3:"scissor"}
reversedict = {"stone":1, "paper":2, "scissor":3}

you = reversedict[yourstr]

print("You chose:", your_dict[you])
print("Computer chose:", your_dict[computer])

if(computer==you):
    print('its draw!')

else:
    if(computer==1 and you==2):
        print("you won")
    elif(computer==1 and you==3):
        print("computer won")
    elif(computer==2 and you==1):
        print("computer won")
    elif(computer==2 and you==3):
        print("you won")
    elif(computer==3 and you==1):
        print("you won")
    elif(computer==3 and you==2):
        print("computer won")

        

