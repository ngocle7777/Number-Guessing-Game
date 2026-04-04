import random
def user_choice():
    welcome=print("Number Guessing Game")
    level=input("Choice Level: easy, medium or hard: ")
    if level=="easy" or level=="Easy":
        random_num=random.randint(0,5)
    elif level=="medium" or level=="Medium":
        random_num=random.randint(0,10)
    elif level=="hard" or level=="Hard":
        random_num=random.randint(0,50) 
    def game():
        while True:
            score=0
            num=int(input("Your answer: "))
            if num==random_num:
                score+=1
                print("You're right 🎉")
                print(f"Thanks for playing! The number was {random_num}. Goodbye <3 ")
                break
            elif num<random_num:
                print("Too Low")
            elif num>random_num:
                print("Too High")                
            ques=input("Do you want to play again? Y/N: ").upper()
            if ques!="Y":
                print(f"Thanks for playing! The number was {random_num} and the score was {score} .Goodbye and see you again!")
                break
    game()
user_choice()


 




