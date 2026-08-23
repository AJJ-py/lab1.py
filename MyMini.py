def greet():
    print("==============================================================")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~NUM BOT~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("==============================================================")

    
def num():
    print()
    print("=> Select an operation")
    print()
    print('''Your options  :
                1. Check Prime Number
                2. Check Palindrome String
                3. Reverse a Number
                4. Calculate Factorial
                5. Print Fibonacci Sequence
          ''')
    print("-------------------------------------------------------------")
    option = int(input("Your operation  (1/2/3/4/5)...enter 0 for exit :"))
    print("-------------------------------------------------------------")
    


    print()

    if option==0:
        print("Thank U For using NumBot !")
        print("-------------------------------------------------------------")
        return
    elif option==1:
        prime()
    elif option==2:
        palindrome()
    elif option==3:
        reverse()
    elif option==4:
        fact()
    elif option==5:
        fib()
    else:
        print("Error ! Enter a valid option...")
        print("-------------------------------------------------------------")
        print()
        num()

def prime():
    n=int(input("Enter a number : "))
    print()
    c=0
    if n>1:
        for i in range(2,n):
            if n%i==0:
                c+=1
        if c>=1:
            print(f"{n} is Composite number")
        else:
            print(f"{n} is Prime number")
        print("-------------------------------------------------------------")
        print()
        num()
    else:
        print("Enter a number greater than 1...")
        print("-------------------------------------------------------------")
        print()
        prime()
    
        
        

def palindrome():
    n=input("Enter a string : ").lower()
    print()
    b=n[::-1]
    if b == n:
        print(f"{n} is a palindrome")
    else:
        print(f"{n} not a palindrome")
    print("-------------------------------------------------------------")
    print()
    num()

    
def reverse():
    n=int(input("Enter a number :"))
    print()
    a=str(n)
    b=a[::-1]
    b=int(b)
    print(f"Reverse of {n} is {b}")
    print("-------------------------------------------------------------")
    print()
    num()


def fact():
    n=int(input("Enter a number : "))
    print()
    i=0
    Fact=1
    while i<n:
        i+=1
        Fact*=i
    print(f"Factorial of {n} is : {Fact} ")
    print("-------------------------------------------------------------")
    print()
    num()


def fib():
    n=int(input("Enter a number : "))
    print()
    print("Fibanocci series...")
    x=0
    y=1
    List=[0,1]
    for i in range(0,n-2):
        z=x+y
        List.append(z)
        x=y
        y=z
    for i in List:
        print(i,end=' ')
    print()
    print("-------------------------------------------------------------")
    print()
    num()
                
    
    
        
        


        
        


    
        
    

greet()
    
num()


    

        
