# Program that check accept number and check whether it is prime or not 

Num=int(input("Enter a number : "))
if Num > 1: 
    for i in range(2,Num):
        if Num%i==0:
            print(" Not prime number")
            break

    else:
        print(" prime number")

else:
    print("Not a prime number")    