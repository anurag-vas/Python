import random

num = random.randint(1,100)
tries = 0
while True:
    guess = int(input("Guess the number "))
    tries+=1

    if guess==num:
        print(f"Hurray you got it in {tries} tries")
        break
    elif guess>num:
        print("guess  lower")
    elif guess<num:
        print("guess higher")
    
        
    