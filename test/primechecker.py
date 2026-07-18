num = int(input("enter a number"))
if (num <= 1):
    print("mot prime") 
else:
    prime=True
    for i in range(2, int(num ** 0.5)+1):
        if num% i == 0:
            prime =False
            if prime:
                print("prime")
            else:
                print("not prime")