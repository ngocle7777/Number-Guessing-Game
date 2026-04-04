import random
high_score=0
def user_choice():
    score=0
    print("Number Guessing Game")
    level=input("Choice Level: easy, medium or hard: ").lower()
    if level not in ["easy","medium","hard"]:
        print("Invalid level")
        return
    if level=="easy":
        random_num=random.randint(0,5)
        heart=5
        welcome=print(f"your heart are {heart}❤")
    elif level=="medium":
        random_num=random.randint(0,10)
        heart=3
        welcome=print(f"your heart are {heart}❤")
    elif level=="hard":
        random_num=random.randint(0,50)
        heart=3
        welcome=print(f"your heart are {heart}❤")
def game():
    global score
    global heart
    global high_score
    while True:
        try:
            num=int(input("Your answer: "))
        except ValueError:
            print("Please enter a number")
            continue
        if num==random_num:
            score+=1
            high_score=score
            print("You're right 🎉")
            print(f"Thanks for playing!The number was {random_num} and the high score was {high_score}. Goodbye <3 ")
            break
        elif num<random_num:
            heart-=1
            print(f"Too Low, Your hearts are {heart}❤ ")
        elif num>random_num:
            heart-=1
            print(f"Too High, Your hearts are {heart}❤")
        if heart ==0:
            print("You failed")
            ques=input("Do you want to play again? Y/N: ").upper()
            if ques=="Y":
                user_choice()
            else:
                print(f"Thanks for playing!The number was {random_num} and the score was {score} and the high score was {high_score}.Goodbye and see you again!")
                break
    game()
user_choice()


 




