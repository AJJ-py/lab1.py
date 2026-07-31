#1
string=input("Enter a String:")
print("Length is:", len(string))

#2
a=input("Enter a String:")
print(a[::-1])

#3
a=['a','e','i','o','u']
b=input("Enter a String:")
vowel=0
for i in b:
    if i in a:
        vowel+=1
print("Vowel count:",vowel)

#4
a=input("Enter a String:")
b=a[::-1]
if a==b:
    print("True")
else:
    print("False")

#5
a=input("Enter a String:")
upper=0
lower=0
for i in a:
    if i.isupper():
        upper+=1
    elif i.islower():
        lower+=1
print("Upper",upper)
print("Lower",lower)

#6
a=input("Enter a String:")
b=a.split()
print(''.join(b))


#7
a=input("Enter a String:")
word=0
b=a.split()
for i in b:
    word+=1
print("Count of total words",word)


#8
a=['a','e','i','o','u']
b=input("Enter a String:")
for i in b:
    if i in a:
        print('_',end='')   
    else:
        print(i,end='')

print('\n')
#9
a=input("Enter a string:")
print(a[0] +' '+ a[len(a)-1])


#10
a=input("Enter a string:")
b=a.title()
print(b)


#11
a=input("Enter a string:")
if a.isdigit():
    print("True")
else:
    print("False")


#12
a=input("Enter a string:")
sub=input("Enter substring:")
print("Count",a.count(sub))



#13
a=input("Enter a stirng:")
b=a.swapcase()
print(b)


#14
a=['a','e','i','o','u']
b=input("Enter a String:")
for i in b:
    if i in a:
        print('',end='')   
    else:
        print(i,end='')

print('\n')
#15
a=input("Enter a string:")
b=a.split()
for i in b:
    for j in i:
        print(i[::-1],end=' ')
        break
print('\n')
#b=[]
#for  i in range (65,123):
 #   if 91<=i<=96:
  #      continue
   # else:
    #    b.extend([chr(i)])

#panagram-16
a=[chr(x) for x in range(65,123) if  65<=x<=90 or 97<=x<=122 ]
b=[]
string=input("Enter a string:").split()
c=''.join(string)
for i in c:
    if i not in b:
        b.extend([i])
if  len(b)==26:
    print("True")
else:
    print("False")

#17
a=input("Enter a string")
b=a.split(' ')
length=0
word=0
for i in b:
    if length<len(i):
        length=len(i)
        word=i
print('longest word:',word)


#18  
a=input("Enter String 1 with space between letters:").split()
b=input("Enter String 2(space):").split()
c=list(sorted(a))
d=list(sorted(b))
if c== d:
    print("True")
else:
    print("False")

#19
a=list(input("Enter a string:"))
b=[]
for i in a:
    if i not in b:
        b.extend([i])
c=''.join(b)
print("String without duplicates:",c)


#20
a=list(input("Enter a string"))
b=[]
c=[]
for i in a:
    if i not in b:
        b.extend([i])
for i in b:
    d=a.count(i)
    c.extend([i,d])
print(c)
    
