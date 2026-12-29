# #guess the number. 


# import random
# n = random.randint(1,100)
# tries = 0
# while True:
#     guess = int(input("Guess your number from 1 to 100 :-"))
#     tries+=1
#     if guess==n:
#         print(f"you got it in {tries} tries")
#     elif guess>n:
#         print("Guess Lower")
#     elif guess<n:
#         print("Guess Higher")


# #head or tail
# import random
# score = 0
# guess = input("Guess Head or Tail")

# while guess == random.choice("h","t"):
#     score+=1
#     print("correct",score)
#     guess = input("Head or tails? (h/t)")
# print("wrong ! game over","final score",score)

# import random
# sec = random.choice(["h","t"])
# score = 0

# while True:
#     guess = input("enter head or tail (h/t) ")
#     score+=1
#     if guess==sec:
#         print(f"correct {score}" )
#     else:
#         print("wrong input game over")