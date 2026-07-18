num = int(input("enter a no"))
ori = num
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10
if ori == rev:
    print("palindrone num")
else:("not a palindrone num")