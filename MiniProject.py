def greet():
    print()
    print("~~          Welcome to ValidBot          ~~")
    print()

    
def validator():
    print("============================================")
    print("               Choose the sum")
    print("============================================",end="\n\n")
    sums = ["1.Odd or Even","2.Positive or Negative","3.Vowels or Consonants","4.Count the digits","5.Sum of Digits"]
    
    for i in sums:
        print(i)
    print()
    print("============================================")
    choice = int(input("Enter the Choice (1/2/3/4/5/(for exit 0)) : "))
    print("============================================")
    checkChoice(choice)
    

def checkChoice(choice):
    if choice==0:
        return
    elif choice==1:
        oddOrEven()
    elif choice==2:
        positiveOrNegative()
    elif choice==3:
        vowelsOrConsonants()
    elif choice==4:
        countTheDigits()
    elif choice==5:
        SumOfDigits()
    else:
        print("Invalid Option ! Try Again")
        validator()

def oddOrEven():
    n=int(input("Enter the number : "))
    print("--------------------------------------------")
    print("Your Answer",end=" ")
    if n%2==0:
        print(n,"is Even Number")
    else:
        print(n," is Odd Number")
    print("--------------------------------------------")
    validator()

def positiveOrNegative():
    n=int(input("Enter a Number:"))
    print("--------------------------------------------")
    print("Your Answer",end=" ")
    if n>0:
        print(n,"is Positive number")
    elif n==0:
        print(n,"is Zero")
    else:
        print(n,"is Negative number")
    print("--------------------------------------------")
    validator()

def vowelsOrConsonants():
    n=input("Type an alphabet:").lower()
    m=['a','e','i','o','u']
    print("--------------------------------------------")
    print("Your Answer",end=" ")
    if (ord(n)>96 and ord(n)<123) or (ord(n)>64 and ord(n)<91):
        if n in m:
            print(n," is Vowel")
        else:
            print(n," is Consonant")
    else:
        print("Incorrect input")
    print("--------------------------------------------")
    validator()
        
def countTheDigits():
    n=int(input("Enter a Number:"))
    print("--------------------------------------------")
    print("Your Answer",end=" ")
    Count=0
    while n>0:
        Count+=1
        n=n//10
    print("Number of Digits :",Count)
    print("--------------------------------------------")
    validator()

def SumOfDigits():
    n=int(input("Enter a Number:"))
    print("--------------------------------------------")
    print("Your Answer",end=" ")
    Sum=0
    while n>0:
        Sum+=(n%10)
        n=n//10
    print("Sum of digit : ",Sum)
    print("--------------------------------------------")
    validator()
   
        
         
greet()
validator()
