num = int(input("enter a no"))
temp = abs(num)
digit = len(str(temp))
sumofpower = 0
n= temp
while n>0:
    digit= n % 10
    sumofpower += digit ** digit
    n = n//10
    if temp == sumofpower:
        print("armstrong no")
    else:
        print("not an armstrong no")
