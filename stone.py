import random

cscore = 0
hscore = 0
while True:
    print(f"hscore {hscore} and computer score {cscore}")
    user = int(input("choose 1 for stone, 2 for paper, 3 for scissor "))
    comp = random.randint(1,3)
    if user==1 and comp==3:
         hscore+=1
         print("user won")
       
    elif user==2 and comp==1:
        hscore+=1
        print("user won")
        

    elif user==3 and comp==2:
        hscore+=1
        print("user won")
        

    elif user==comp:
        print("tie")
    else:
        cscore+=1
        print("comp won")
        
    if cscore==5:
        print("computer won")
        break
    elif hscore==5:
        print("user won")
        break
        