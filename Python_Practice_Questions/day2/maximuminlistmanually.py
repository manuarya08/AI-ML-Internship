numbers = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    value = int(input("Enter number: "))
    numbers.append(value)

maximum = numbers[0]

for num in numbers:
    if num > maximum:
        maximum = num

print("Maximum number is", maximum)