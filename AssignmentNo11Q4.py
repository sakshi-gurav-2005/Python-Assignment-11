# Program that aceept number and print its reverse 

Num=int(input("Enter a number : "))
while Num >=1:
    digit = Num % 10
    print(digit )
    Num= Num // 10