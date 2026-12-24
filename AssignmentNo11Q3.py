# program that accept number and print sum of its digit :

Num=int(input("Enter a number : "))
sum=0
while Num > 0:
    digit= Num % 10    # used to access last digit of number
    sum=sum + digit 
    Num= Num // 10  # used to remove number which is access
print(" total sum of number is : ",sum)