import random
welcome=print("Number Guessing Game")
your_choice=int(input("You want to limit the game from 0 to: "))
random_num=random.randint(0,your_choice)
def game():
    while True:
        num=int(input("Please tell me your number: "))
        if num==random_num:
            print("You're right")
        else:
            print("You failed")        
        ques=input("Do you want to play again? Y/N: ").upper()
        if ques!="Y":
            print(f"Thanks for playing! The number was {random_num}.Goodbye")
            break
        
game()  


