from random import shuffle

#get input from user
print(["*","*","*"])
guess=int(input("Choose any one number to guess ball position 1,2 or 3: "))

while guess not in [1,2,3]:
    print(f"{guess} is not a valid input")
    guess=int(input("Choose any one number from 1,2 or 3: "))

my_list=[" ","O"," "]
shuffle(my_list)
ball="O"
pos=my_list.index(ball)+1

def checkguess(my_list,guess):
    if my_list[guess-1]=="O":
        return True
    else:
        return False

if checkguess(my_list,guess)==True:
    print(f" Ball is in: {pos} {my_list}")
    print("You Won!! Correct guess :)")
else:
    print(f"Ball is in: {pos} {my_list}")
    print("Sorry,You Lost!! Wrong guess :(")

print("Thanks for playing!")