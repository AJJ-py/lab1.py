#1
lst=[1,2,3,4,5]
print("Sum",sum(lst))

#2
lst=[3,9,2,7,5]
print("Max value:",max(lst))

#3
lst=[1,2,3,4,5,6]
odd=0
even=0
for i in lst:
    if i%2 == 0:
        even+=1
    elif i%2==1:
        odd+=1
print("Even:",even)
print("Odd",odd)


#5
lst=[4,8,6,2]
c=0
for i in lst:
    c+=i
b=c/len(lst)
print("Avg :",b)


#7
a=[5,1,8,9,2]
second=0
first=0
for i in a:
    if i>first:
        second=first
        first=i
print("Second max:",second)


#8
a=[1,2,3,2,1]
b=[1,2,3,4]
c=a[::-1]
d=b[::-1]
if a==c:
    print("True--palindrome")
else:
    print("False--not a palindrome")
if b==d:
    print("True--palindrome")
else:
    print("False--not a palindrome")
    

#10
a=[1,2,3,5]
value=1
for i in a:
        if i!=value:
            print("Missing value:",value)
        else:
            value+=1



#remove neg   ---20
a=[1,-2,3,-4,5]
b=[]
for i in a:
    if i > 0:
        b.extend([i])
print("Positive list:",b)
    

#19
a=[1,2,3,4,5]
b=list(sorted(a))
if a==b:
    print("True--ascending order")
else:
    print("False--not in ascending order")

    
#18
a=[x**2 for x in range(1,5)]
print("Squared list",a)



#17
a=[7,3,9,2,6]
minimum=0
maximum=0
for i in a:
    if a[0]<i:
        maximum=i
    elif a[0]>i:
        minimum=i
print("Minimum element:",minimum)
print("Maximum element:",maximum)
        

#15
a=[x for x in range(1,7)]
b=[]
c=[]
for i in a:
    if i % 2 == 0:
        b.extend([i])
    elif i % 2 == 1:
        c.extend([i])
print("Even:",b)
print("Odd:",c)
        
#no dupe  --6
a=[1,2,2,3,4,5,5,5]
b=[]
for i in a:
    if i not in b:
        b.extend([i])
print("New list:",b)
   
    
#9
a=[0,1,0,3,12]
b=[]
zero=0
for i in a:
    if i==0:
        zero+=1
    else:
        b.extend([i])
for i in range(zero):
    b.extend([0])
print(b)
    
#13
a=[1,2,3,4]
b=[3,4,5,6]
c=[]
for i in a:
    if i in b:
        c.extend([i])
print("common elements",c)


#14
Input=[1,2,2,3,3,3]
b=[]
for i in Input:
    if i not in b:
        j=Input.count(i)
        b.extend([i,f':{j}'])
print("Frequency :",b)

#12
a=[1,2,3,4,5]
k = int(input("number of shifts:"))
b=a[len(a)-k:len(a)]
c=a[:len(a)-k]
print("List after shifts:",b+c)


#reverse---#4
a=[10,20,30,40]
b=[]
for i in range(len(a)-1,-1,-1):
    b.append(a[i])
print("Reversed list:",b)


#11
Input=[1,2,3,4,5]
target=int(input("Enter target:"))
b=[]
for i in Input:
    for j in Input:
        if i+j==target and i!=j and i<j:
            b.append(list((i,j)))
print("targeted list :",list(b))      

#16
a=[5,2,9,1,5,6]
b=len(a)
i=0
while i<b-1:
    for j in range(b-1):
        if a[j] > a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
    i+=1
print("Bubble sorted list",a)

    
    
