#sum and average of list
#a =[10,20,30,40,50]
#sum = 0
#for i in a:
 #   sum = sum + i
#print(f"sum of list is {sum} and their averge is {sum//len(a)}")


#max element with index
#a =[10,20,90,40,50]
#max = 0
#index = 0
#for i in range(len(a)):
 #   if a[i]>max:
  #      max = a[i]
   #     index = i

#print(f"max number is {max} with index {index}")

#second max element 
'''a =[10,98,90,40,64,56,97,50]
max = 0
max2=0
index = 0
index2=0
for i in range(len(a)):
    if a[i]>max:
        max2=max
        max = a[i]
        index2=index
        index=i
    elif a[i]>max2:
        max2 = a[i]
        index2 = i

print(f"max {max} with index {index} and max2 {max2} with index {index2}")'''

#list is sorted or not
'''
a =[10,20,30,40,50]
for i in range(len(a)-1):
    if a[i]<a[i+1]:
        continue
    else:
        print("not sorted")
        break
else:
    print("sorted")
'''
#left rotation by 1
'''
a =[10,98,90,40,64,56,97,50]
for i in range(len(a)-1):
    a[i],a[i+1]=a[i+1],a[i] #swapping

print(a) '''

#left rotation by k
'''   
k = int(input("how many time yot want to swap "))
a =[10,98,90,40,64]

for i in range(k):
    for i in range(len(a)-1):
        a[i],a[i+1]=a[i+1],a[i] #swapping

print(a) '''
#right rotation 
'''
a =[10,98,90,40,64,65]

for i in range(len(a)-1,0,-1):
    a[i],a[i-1]=a[i-1],a[i]
print(a) '''

#reverse list
'''
a =[10,98,90,40,64,65]
b =[]

for i in range(len(a)-1,-1,-1):
    b.append(a[i])
print(b) '''

#two pointer
'''
a =[10,98,90,40,64,65]
b = len(a)-1
for i in range(len(a)//2):
    a[i],a[b]=a[b],a[i]
    b = b-1
print(a)'''

#linear search
'''
a = [10,20,34,54,65,34,64]
search = 6
for i in range(len(a)-1):
    if a[i]==search:
        print(f"num found at index {i}")
        break
else:
    print("not found")'''

#binary search
'''
a = [10,20,34,45,66,77,88,99]
search = 11
start = 0
last = len(a)-1
mid = (start + last)//2

while start<=last:
    if a[mid]==search:
        print(f"middle already at {mid}")
        break
    elif a[mid]<search:
        start = mid +1
        mid = (start + last)//2

    elif a[mid]>search:
        last = mid -1
        mid =(start + last)//2
else:
    print("no such exist")'''
#bubble sort
'''
a =[100,98,90,40,64,65]
for j in range(len(a)-1):
    for i in range(len(a)-1):
        if a[i]>a[i+1]:
            a[i],a[i+1]=a[i+1],a[i]
print(a) '''
#selection sort
'''
a =[100,98,90,40,64,65]
for i in range(len(a)-1):
    j = i+1
    min = i
    for k in range (j,len(a)):
        if a[k]<a[min]:
            min = k
    a[i],a[min]=a[min], a[i]
print(a) '''

'''
a =[1,2,3,4,5]
for i in range(len(a)):
    if a[i]%2==0:
        a[i]=0
print(a). '''
def replace_even_with_zero(lst):
    for i in range(len(lst)):
        if lst[i]%2==0:
            lst[i]=0
    return lst

lst = list(map(int, input().split()))
print(replace_even_with_zero(lst))

        
