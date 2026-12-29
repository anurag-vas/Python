#comments
'''multi line comment
hhreue
r5ye4y4y'''
# drgehtjj
# juuryrtry cmd +?
# uruye55ey

#variables
#rules
#1 cant use spaces
#2cant start from number
#3special character should not be used

#ways of showing spaces
#Pascal case.  NumberOne = 12
#camel case.   numberOne = 12
#snake case.   number_one = 12


#data types
#inside variable we store data types

#Numbers
#1 int. - infinite, 0 ,infinite        int=12
#2float.  Decimal and fraction values.  float=5.0 or 22/7
#3 complex. for imaginary values 24j iota  complex = 20j

#boolean
# True or False

#String 
# you can write anything inside ' ' or ""

#deep dive 
#indexing in string
    #   -7,-6,-5,-4,-3,-2,-1. -ve indexing
# a = BATTERY
#     0,1,2,3,4,5,6. +ve indexing
# print(a[0]) index of. a at zero


#slicing in string
# [start:stop:steps]
# a ="How are you"
# print(a[0:3:1]) stop should be +1

# a ="How are you"
# print(a[0:3:1])

# a ="sheryians"
# print(a[0:4:2]) 0 to 4 index with 2 steps

#default values step =1 and start = start index(0) and stop is -1 a[:]

# a = "sheryians"
# print(a[3:-1]) should be left empty space for stop
# print(a[::-1])

 #type conversion and type casting = print(type(age))
#   age ="24".   string

# 1 int()    age = int(age). print(type(age)) integer. only digit
# 2 str()    age = str(age). print(type(age)). string
# 3 float().  age = float(age). print(type(age)). float
# 4 bool().   age = bool(age).  print(type(age)). bool

#falsy value
#  0,
# 0.0,
# false,
# "",
# [],
# (),
# {} 
# rest all are truthy value
 
# input and outputs

# a = input("enter your detail")   input detail given by user


# print(a)  shows output
# print("hello",a)  using comma 
# or 
# print(f"hello {a}") formatted string

# a = int(input("your no."))

#operators

#arithmetic operators   used between numbers
#(+ addition
#  ,- subtract,
# * multiply,
# / division(float) ,
# // floor division remove decimal value
# ,% modulus gives remainder,
# ** raise to the power)

# a =int(input())
# b =float(input())
# c=int(input())

# print((a*b*c)/100)#simple intrest

# print((a*(1+(b/100))**c)-a)# compound intrest

#Question------------------------------------------------------------------------------------------------------------------------------

# a = int(input())
# b = int(input())

# print(a+b)
# print(b-a)
# print(a*b)
# print(a/b)

# price = int(input())
# quantity = int(input())
# print(price*quantity)

# a = int(input())
# b = int(input())
# c = int(input())

# print((a+b+c)/3)

# a = int(input())
# print(a*a)


# a = int(input())
# h = a//60
# c = a%60
# print(f"{h} hours {c} minutes")


# a = int(input())
# rem = a%5
# print(rem)


# a = int(input())
# b = int(input())
# print(a**b)
#---------------------------------------------------------------------------------------------------------------------------------------

#Assignment operator  1. = equals to
# short hand operator  a+=10. a=a+10
# (+=,-=,/=,//=,%=,**=)


#Comparison operators
# >,<,!=,==,<=,>= (greater than,less than then,not equal,equal equal,less than equal to,greater than equal to)

# comparison operator results will always be in boolean
# print(12==12.1)False
# print(45!=34)True
# print(5>5)False
# print(5<=6)True
# print(23!=23)False

#logical operator
# AND     OR      Not

# a=10
# b=1
# c=2
# d=5
# print(c>a and c>b and c>d) all must be true for AND operator if one is false then result will be false
# print(c>a or c>b or c>d) only one should be true. OR operator only one is true result will be true

#not operator
#this operator convert true to false or false to true
# print( not 12==12) #false. by conversion

# operator questions
# a = int(input("first number"))
# b = int(input("second number"))
# print(a==b)

# a = int(input("first number"))
# a+=10
# print(a)

# a = int(input("first number"))
# a-=5
# print(a)

# a = int(input("first number"))
# b = int(input("second number"))
# print(a>=b or b>=a)

# a = int(input("first number"))
# b = int(input("second number"))
# print(a==b)


#control flow statement

#if else conditional statement

# age = int(input("tell your age :- "))

# if age>18:
#     print("You can vote")                #identation is most important
# else:                                  #does not take condition
#     print(f"You can vote after {18-age} Years.")


# a = int(input("first number :-"))
# b = int(input("Second number :-"))

# if a>b:
#     print(f"First is bigger")       # ladder if elif else
# elif b>a:
#     print(f"Second is bigger")
# else:
#     print("both are equal")

# money = int(input("tell your note :- "))
# if money ==10:
#     print("kurkure")
# elif money==20:
#     print("choco bar")
# elif money==100:
#     print("momos")
# elif money==500:
#     print("party")
# else:
#     print("nakli note")
    
#questions
# a = int(input("first number"))

# if a>0:
#     print("Positive")
# else:
#     print("Negative")

# a = int(input("first number"))

# if a%2==0:
#     print("Even")
# else:
#     print("Odd")

# a = int(input("first number"))
# b = int(input("second number"))

# if a>b:
#     print(f"{a} is bigger than {b}")
# else:
#     print(f"{b} is bigger than {a}")

# a = int(input("first number"))
# b = int(input("second number"))

# if a==b:
#     print(f"{a} and {b} are equal")
# else:
#     print(f"{a} and {b} are not equal")
    

# marks = int(input("first number"))
# if marks>=40:
#     print("Pass")
# else:
#     print("Fail")

# a = int(input("first number"))
# if a==0:
#     print("Zero")
# else:
#     print("Not Zero")


# a = int(input("first number"))
# b= int(input("first number"))
# c = int(input("first number"))
# if a==b and b==c:
#     print("All are equal")
# elif a==b or b==c or c==a:
#     print("Any two are equal")
# else:
#     print("none are equal")

# char =input("Enter your gender :- ")
# if char =="M" or char=="m":
#     print("Good morning Sir")
# elif char=="F" or char=="f":
#     print("Good morning mam")
# else:
#     print("Enter valid gender")

# year = int(input("enter your year :- "))
# if year%100!=0 and year%4==0 or year%400==0:
#     print("Leap year")
# else:
#     print("not a leap year")


# Problem 1: Time-based Greeting

# Take the hour (0 to 23) from the user and print a greeting.

# | Hour                | Output         |
# |---------------------|----------------|
# | 5 to 11             | Good Morning   |
# | 12 to 16            | Good Afternoon |
# | 17 to 20            | Good Evening   |
# | Otherwise           | Good Night     |
# | Below 0 or above 23 | Invalid hour   |                           

# IMP point:
# Validate the input first. After that, the last `else` only
# receives 21 to 23 and 0 to 4.

# a = int(input("enter hour from 0 to 23 :-"))
# if a<0 or a>23:
#     print("invalid hour")
# elif a>=5 and a<=11:
#     print("Good Morning")
# elif a>=12 and a<=16:
#     print("Good Afternoon")
# elif a>=17 and a<=20:
#     print("Good Evening")
# else:
#     print("Good Night")

# Problem 2: Largest of Three Numbers

# Take three numbers from the user and print the largest one
# WITHOUT using max().
# If all three are equal, print that all are equal.

# a = int(input("first number:- "))
# b = int(input("Second number:- "))
# c = int(input("third number:- "))

# if a==b and b==c:
#     print("All are equal")
# elif a>b and a>c:
#     print("A is bigger")
# elif b>a and b>c:
#     print("B is bigger")
# else:
#     print("C is bigger")

# Problem 3: Login Check

# The correct username is `admin` and the correct password is `1234`.

# | Input                            | Output           |
# |----------------------------------|------------------|
# | Both correct                     | Login successful |
# | Username correct, password wrong | Wrong password   |
# | Anything else                    | User not found   |            

# IMP point:
# This is a 7 IF. The password is checked only after the
# username is correct.

# username = input("Enter your username:- ")
# password =input("Enter your password:- ")

# if username == "admin" and password == "1234":
#     print("Login successful")
# elif username=="admin":
#     print("wrong password")
# else:
#     print("User not found")

# Problem 4: Movie Ticket Price

# Take the age and the day of the week from the user.

# | Age          | Price       |
# |--------------|-------------|
# | Below 5      | Free        |
# | 5 to 59      | ₹200        |
# | 60 and above | ₹100        |
# | Negative     | Invalid age |

# Extra rule:
# On Tuesday, give a ₹50 discount to everyone who pays.
# The price never goes below ₹0.

# IMP points:
# - .lower() makes "Tuesday", "TUESDAY" and "tuesday" all work.
# - The discount applies only when price > 0, so a free ticket
#   never becomes negative.
# - `elif age < 60` is enough, because a student who reaches that
#   line is already 5 or older.


# age = int(input("Enter your age:- "))
# day =input("Enter your day:- ")
# if age<0:
#     print("invalid age")
# elif age<5:
#     price = 0
# elif age<=59:
#     price =200
# elif age>=60:
#     price =100

# if age>=5 and day =="Tuesday":
#     price = price - 50
#     print(f"the price of your ticket is {price}")

#loops
#two types of loops
#for loop
#while loop

#for loop
#range function. range(start,stop+1,step). stop position is mandatory to give, start and steps by default are 0 and 1
# pass jab kuch bhi na ho


# a = range(0,11,1)
# for i in a:
#     print(i)


# for i in range(20,71):
#     print(i)
# for i in range(-20,21):
#     print(i)
# for i in range(80,-51,-1):
#     print(i)

# for i in range(5,51,5):
#     print(i)

# a=int(input("number table :-"))
# for i in range(a,a*10+1,a):
#     print(i)

# n=int(input("number :-"))
# for i in range(1,n+1):
#     print(i)

# n=int(input("number :-"))
# for i in range(n,0,-1):
#     print(i)

# n=int(input("number :-"))
# for i in range(1,n+1):
#     if i%2==0:
#         print(i)

# n=int(input("number :-"))
# for i in range(1,n+1):
#     if i%2!=0:
#         print(i)
   
# n=int(input("number :-"))
# for i in range(1,11):
#     print(n*i)

# n=int(input("number :-"))
# for i in range(n):
#     print("hello world")

# n=int(input("number :-"))
# for i in range(1,n+1):
#     print(i)

# n=int(input("number :-"))
# for i in range(n,0,-1):
#     print(i)

# n=int(input("number :- "))
# for i in range(1,11):
#     print(f"{n} * {i} = {n*i} ")

# n=int(input("number :-"))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum)

# n=int(input("number :-"))
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)

# n=int(input("number :-"))
# count = 0
# for i in range(1,n+1):
#     if i%3==0:
#         count +=1
# print(count)
    
# n = int(input("enter your number:- "))
# for i in range(1,n+1):
#     print(i**2)

# n=int(input("number :-"))
# even_sum = 0
# for i in range(1,n+1):
#     if i%2==0:
#         even_sum+=i
# print(even_sum)

# n=int(input("number :-"))
# sum = 0
# for i in range(1,n+1):
#     sum = sum + i**3
# print(sum)

# n = int(input("range of num:- "))
# even_sum = 0
# odd_sum = 0

# for i in range(1,n+1):
#     if i%2==0:
#         even_sum+=i
#     else:
#         odd_sum+=i
# print(f"sum of even is {even_sum} and the sum of odd is {odd_sum}")


# n = int(input("range of num:- "))
# for i in range(1,n+1):
#     if i%3 ==0 or i%5==0:
#         print(i)


#factors of a number
# n = int(input("which number factor you want:-"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

# n = int(input("which number factor you want:-"))
# count = 0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("prime")
# else:
#     print("not prime")

# n = int(input("you want:-"))
# for i in range(1,n+1):
#     if i%3==0:
#         print(i)

# n = int(input("enter your number:- "))
# sum = 0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
# if n==sum:
#     print("Perfect Number")
# else:
#     print("Not a perfect number")

# n = input("write your string ")
# count = 0
# for i in n:
#     if i in "aeiouAEIØU":     #membership operator
#         count+=1
    
# print(count)


# n = int(input("enter number of iteration"))
# max = 0
# for i in range(n):
#     num = int(input("enter number"))

#     if num > max:
#         max = num
# print(max)



# n = int(input("enter number of iteration"))
# min = float('inf')
# for i in range(n):
#     num = int(input("enter number"))

#     if num < min:
#         min = num
# print(min)

# n = int(input("enter number of iteration"))
# sum = 0
# count = 0
# for i in range(n):
#     num = int(input("enter number"))
#     sum+=num
#     count+=1
# average =sum/count
# print(average)

# n = int(input("which number factor you want:-"))
# sum =0
# for i in range(1,n//2+1):      n//2+1 to improve time complexity
#     if n%i==0:
#         sum+=i
# print(f"the sum of factors is {sum})

# n = int(input("which number factor you want:-"))
# count = 0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("prime")
# else:
#     print("not prime")

# n = input("enter mun ")
# for i in n:
#     print(i)

# string = input("enter your string ")
# target = input("ch you want to find ")
# count = 0
# for i in string:
#     if i ==target:
#         count+=1
# print(count)

# text = input("enter your text ")
# lower_count = 0
# upper_count = 0
# for i in text:
#     if i>="a" and i<="z":
#         lower_count+=1
#     elif i>="A" and i<="Z":
#         upper_count+=1
# print(f"{upper_count} and {lower_count}")
    

# break continue else
#break curerent and forward cycle , continue skips the current iteration,else is connected with for loop

# present =0
# absent =0
# for i in range(1,8):
#     n = input("Present or Absent ")
#     if n=="P" or n=="p":
#         present+=1
#     elif n=="A" or n=="a":
#         absent+=1
#     else:
#         print("invalid input")
# print(f"the student is present for {present} days and absent for {absent} days")

# passed=0
# failed=0
# for i in range(1,11):
#     inspect = input("passed or failed ")
#     if inspect == "P" or inspect =="p":
#         passed+=1
#     elif inspect=="F" or inspect =="f":
#         failed+=1
#     else:
#         print("not valid")
# print(f"the number of product that passed are {passed}  in inspection and failed are {failed}")


# total_saving =0
# count = 0
# for i in range(1,8):
#     amount_saved = int(input("enter amount"))
#     total_saving +=amount_saved
    
#     if amount_saved>500:
#         count+=1
# print(f"your total savings is {total_saving} and day greater than 500 is {count}")



# total_units =0
# count = 0
# for i in range(1,8):
#     units = int(input("enter units "))
#     total_units +=units
    
#     if units>10:
#         count+=1
# print(f"your total units is {total_units} and day greater than units  10 is {count}")

# present =0
# absent =0
# for i in range(1,11):
#     n = input("Present or Absent ")
#     if n=="P" or n=="p":
#         present+=1
#     elif n=="A" or n=="a":
#         absent+=1
# attendance_percentage =(present/10)*100
# if attendance_percentage>=75:
#     print(f"the student which are present with 75 % ")
# else:
#     print("not eligible")

# string = input("enter your string ")
# count=0
# for i in string:
#     if i not in "aeiouAEIOU":
#         count+=1
#         print(i)
# print(count)


#hcf 

# a = int(input("enter first number"))
# b = int(input("enter second number"))
# hcf = 1.   any value can be given just to store variable

# for i in range(1,a+1):
#     if a%i==0 and b%i==0:
#         hcf = i
        
# print(hcf)


#lcm

# a = int(input("enter first number"))
# b = int(input("enter second number"))

# if a>b:
#     for i in range(1,a+1):
#         if a*i%b==0:
#             print(a*i)
#             break
# else:
#     for i in range(1,a+1):
#         if b*i%a==0:
#             print(b*i)
#             break

#check number is perfect square

# a =int(input("enter your number"))
# for i in range(1,a+1):
#     if i*i ==a:
#         print("perfect square")
#         break
# else:
#     print("not a perfect square")



#1028 add each digit
# n = input("enter your number")
# sum = 0
# for i in n:
#     sum = sum + int(i)
# print(sum)

#armstrong number
# n = int(input("enter your number: "))
# sum = 0
# power = len(str(n)).   to find length of number
# for i in str(n):        type convrsion to string
#     sum += int(i)**power
   

# if sum == n:
#     print("Armstrong Number")
# else:
#     print("not an armstrong number")

#pallidrome number 121 - 121. naman - naman


#if else question practice

# unit = int(input("electricity units consumed :- "))
# amount = 0
# if unit<=100:
#     amount += unit *5
# elif unit<=200:
#     amount += unit * 7
# elif unit>200:
#     amount += unit*10
# if amount>2000:
#     discount = amount *10/100
# else:
#     discount = 0
# final_amount = amount - discount
# print(f"your monthly bill is {amount}")
# print(f"your discount  is {discount}")
# print(f"your monthly bill is {final_amount}")


# Graduation_percentage = float(input("Enter your percentage:- "))
# Experience = int(input("Enter your experience:- "))
# Score = int(input("Enter your score:-"))

# if Graduation_percentage>=60:
#     if Experience>=2 and Score >=60:
#          print("Selected") 
#     elif Experience<2 and Score >=80:
#          print("Selected")
#     else:
#         print("Rejected")
 
# else:
#      print("Rejected")

#movie reccomendation

# age =int(input("enter your age:- "))
# type =input("enter your movie type:- ")
# tickets = int(input("how many ticket:- "))
# if type=="2D":
#     price = 200
# elif type=="3D":
#     price =300
# total = price * tickets
# if age<=12:
#     discount= total*30/100
# elif age>=60:
#     discount= total*60/100
# else:
#     discount = 0

# if tickets>5:
#     discount+=100
# final_amount = total - discount
# print(f"ypur total amount is:- {total}")
# print(f"Discount on total {discount}")
# print(f"Your net final amount is :- {final_amount}")


#while loop   
# n = int(input("enter your number : "))
# while n>0:         seperation of digit from end always
#  digit =n%10
#  print(digit)
#  n= n//10

# sum of all the digits
# n = int(input("enter your number : "))
# sum = 0
# while n>0:         
#  digit =n%10
#  sum = sum +digit
#  n= n//10

# print(sum)

#print the number in reverse order

# n = int(input("enter your number : "))
# rev  = 0
# while n>0:         
#  digit =n%10
#  rev = rev*10 + digit           0*10 + 9 =9
     #                             9*10 +2 = 92,  92*10 +6 = 926
#  n= n//10

# print(rev)

#pallindrome number

# n = int(input("enter your number : "))
# copy = n
# rev  = 0
# while n>0:         
#  digit =n%10
#  rev = rev*10 + digit           
#  n= n//10

# if rev == copy:
#  print("pallindrome")
# else:
#  print("not a pallindrome")

#strong number

# n = int(input("enter your number "))
# copy = n
# sum = 0
# while n>0:
#     digit = n%10
#     fact =1
#     for i in range(1,digit+1):
#         fact = fact*i
#     sum = sum + fact
#     n//=10 
# if sum==copy:
#     print("Strong Number")
# else:
#     print("Not a Strong Number")

#find all the digits that are prime in a munber

# n = int(input("enter number "))
# while n>0:
#     digit = n%10
#     if digit ==2 or digit==3 or digit==5 or digit==7:
#         print(digit)
#     n//=10

# find all prime number in a range 1-n. ***********************************************************************************
# n = int(input("tell your range "))

# for j in range(2,n+1):
#     n = j                                     can also use j 
#     for i in range(2,n//2+1):
#         if n%i==0:
#             break
#     else:
#         print(n)      ***************************************************************************************************

#print all strong number in range(1-n)

# n = int(input("enter your number"))

# for j in range(1,n+1):

#     n = j
#     copy = n
   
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



#functions in python
#block of code that can be reused again and again 

# a =123
# b=234
# c=435
# d=245

# n = int(input("enter your number : "))
# copy = n
# rev  = 0
# while n>0:         
#  digit =n%10
#  rev = rev*10 + digit           
#  n= n//10

# if rev == copy:
#  print("pallindrome")
# else:
#  print("not a pallindrome")

#the problem is that we can not use this code for multiple vaariables ,,it can be only used for one

#solution to thos problem id function and lets see the syntax

# inbuilt func. 
# print,input,int,float      
#
#  and  user defined function
# def hello():         creating the function
#     print("hello").  print value

# hello()    calling the function

#palindrome prog..
# def palindrome(n:int):      #write integer value a is the parameter
#     copy = n
#     rev  = 0
#     while n>0:         
#         digit =n%10
#         rev = rev*10 + digit           
#         n= n//10

#     if rev == copy:
#         print("pallindrome")
#     else:
#         print("not a pallindrome")
# palindrome(121)     # 121 is a as argument. calling the function
# palindrome(1141)
# palindrome(234)
# palindrome(565)


#parameters ans arguments

# def addition(a,b,c):
#     print(f"your sum of three number is {a+b+c}").  can create multiple parameter and arguments
# addition(12,10,100)

#types of arguments/parameters

#1 positional arguments    abc = 12,12,12
# def info(name,age,number,email):
#     print(f"youe name is {name}")
#     print(f"youe name is {age}")
#     print(f"youe name is {number}")
#     print(f"youe name is {email}")
#you have to provide age before name
#you have default argument or keyword argument

# info(age=23,name="akarsh",number = 122354344,email= "fegef@mail.com")
# info("akarsh",25,email = "dwwreweef",number=234355542)

#you cant use any positional arguments after keyword arguments

#situation 2 you dont have number of one student
#here you can use default parameters
# def info(name,age,email,number = None):#default parmeter 
#     print(f"youe name is {name}")
#     print(f"youe name is {age}")        shalimar sterling
#     print(f"youe name is {number}")
#     print(f"youe name is {email}")
# info("harsh",23,"harsh@gmail.com",1234321343)
#after default paremeter you can not write normal parameter


#stack memory  LIFO last in first out

# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")

# hello1()



#return keyword

# def hello():
#     print("how are you").  print to terminal

#.   return "what is your name"  

#  save value in calling func and then func is printed and we can also save it in variable

# return ke baad koi line execute nahi hogi it is just like break 

# hello()

# a= hello()
# print(a)

# print(hello())

#task
#print number from 1  - 500 after 999 recursion depth reached

# def numbers(n):
#     if n ==501:        condition checking
#         return None
#     print(n)    print
#     numbers(n+1)      recursive func calling to implement it again and again adding 1 each time

# numbers(1)  calling function outside

#numbers(n+1)  print reverse by stack memory LIFO   recursive backtracking
#print(n)

#data structures when you want to store multiple data in one data structures

#*******************************************************    list []     *****************************************************************************
#syntax  a =[1,23,43,45]   store multiiple values ,   Most Powerful Data Structure

#super powers
# 1 Hetrogeneous nature. : list can store any kind of data type at same time
# a =[12,34.2,"hello",[33,44],True]

#2 Ordered : always stored in order way
# a=[10,20,23,45]
# print(a[0])
# print(a[0:3])

#3 Mutable : can change any value of list via indexing 
# a =[10,23,45,65,34]
# a[2] = 30
# print(a)

#4 Duplicates : list can store duplicate items
# a =[12,12,12,12,12]
# print(a)

#List Traversing har ek element tak jana, list is also iterable

#method 1  -> traversing over elements
# a = [10,20,30,40,50]
# for i in a:     can access element only
#     print(i)

#method 2 -> iterating over index
# a = [10,20,30,40,50]
# for i in range(len(a)):    can get index and element both ,,, len start count from 1
#     print(a[i])      index count  start from 0

#list methods
#how many methods are there
# print(dir(list))
# append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']
# append -> jodna
# a = [10,355,52,5,9,20,30,40]
# a.append(50)  add an element at last
# a.clear remove all element from list
# b = a.copy if we make change in b it will not affect a
# print(a.count(10)) count occurance of element in list
# a.extend([1,2,3,4,5]) add iterable to the list like  list in a list
# a.extend(range(100,1001,100))
# a.extend("hello")
# print(a.index(10)) gives index of first element find
# a.insert(1,20) insert element at specified index
# print(a.pop(2)) pop element at specified index
# a.remove(40) remove specified value
# a.reverse() reverse the list
# a.sort() sort list in ascending 
# a.sort(reverse=True) in descending owner
# print(a)



# Questions

#1. print list item in reverse order
# a = [10,89,126,245,45,64,23]
# rev =[]
# for i in range(len(a)-1,-1,-1):
#     rev.append(a[i])        #append item eah time loop runs 
# print(rev)

#2palindrome
# a = [20,10,30,40,30,10,20]
# rev = []
# for i in range(len(a)-1,-1,-1):
#     rev.append(a[i])

# if rev==a:
#     print("pallindromic list")
# else:
#     print("not a pallindromic list")

# 2nd way two pointer index approach

# a = [20,10,30,40,30,10,20]
# last = len(a)-1
# for i in range(0,len(a)//2):
#     if a[i]==a[last]:
#         last = last -1
#         continue
#     else:
#         print("not a pallindrome")
#         break
# else:
#     print("pallindrome")
         
    
#while question number in increasing order
# n = int(input("enter number "))
# ans ="yes"
# while n>=10:
#     digit = n%10
#     next_digit = (n//10)%10

#     if next_digit>=digit:
#         ans="no"
#     n//=10
# print(ans)


#mmean in list
# list =[1,2,3,4,5]
# n = len(list)  #count the no. of element in list
# sum = 0
# for i in range(len(list)):
#     sum +=list[i]
# print(f"mean is {sum/n}")
    
# #remove duplicate in list 

# n =[1,3,4,5,3,4,5]
# res = []
# for i in n:
#     if i not in res:
#         res.append(i)
# print(res)




