num = int(input("enter a no"))
num = abs(num)
total = 0
while num>0:
    total += num % 10
    num = num // 10
    print("sum of digits=",total)