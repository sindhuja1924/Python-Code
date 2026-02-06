#importrandomlibrary
import random
#assignrandomnumbertovariable
num = random.randint(10,60)

#set5turnsforuser
for i in range(5):
    #userentersanumber
    guess = int(input("Enter a number between 10 and 60:"))
    #checkifguessnumberissameasrandomgenerated
    if num == guess:
     print("You Win")
     break
    
    elif num>guess:
     print("Sorry, the number is greater than your guess.")
    elif num<guess:
     print("Sorry, the number is less than your guess.")

#after5iterationsloopbreakandnumberprinted
print("The number is:", num)
