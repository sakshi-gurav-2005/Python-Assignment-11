# Program that accept number and check whether that is palindrome or not : 

Num=int(input(" Enter a number : "))
original =Num
Reverse=0
while Num >= 1:
    digit=Num%10
    Reverse=Reverse*10+digit
    Num= Num //10 
print(Reverse)

if original == Reverse :
    print("it is palindrome ")

else:
    print("it is not palindrome") 
