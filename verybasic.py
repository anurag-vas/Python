# n = int(input("enter your number"))
# copy = n
# sum = 0
# while n>0:
#     digit = n%10
#     fact =1
#     for i in range(1,digit+1):         strong Number
#         fact = fact * i
#     sum = sum + fact
#     n//=10
# if sum == copy:
#     print("strong number")
# else:
#     print("not a strong number")


#find all digit that are prime in a number

# n = int(input("enter your number "))
# while n>0:
#     digit = n%10
#     if digit ==2 or digit==3 or digit==5 or digit==7:
#         print(digit)
#     else:
#         pass
#     n//=10


#find all prime number in a range
# n = int(input("enter your range "))
# for i in range(2,n+1):
#     n = i
#     for j in range(2,n//2+1):
#         if n%j==0:
#             break
#     else:
#         print(n)


#strong number in range
# n = int(input("enter your number"))

# for j in range(1,n+1):
#     copy =j
#     n = j
   
#     sum = 0
#     while n>0:
#         digit = n%10
#         fact =1
#         for i in range(1,digit+1):         
#             fact = fact * i
#         sum = sum + fact
#         n//=10
#     if sum == copy:
#         print(copy)
