# Program that accept number and print count of digit in that number : 

Num=int(input("Enter Number : "))
count=0
while Num >= 1:
    digit = Num % 10
    count+=1
    Num = Num // 10

print("count of entered number is : ",count)