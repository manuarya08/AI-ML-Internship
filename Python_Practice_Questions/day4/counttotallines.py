file_name = input("Enter file name: ")

file = open(file_name, "r")

count = 0

for line in file:
    count += 1

print("Total lines:", count)

file.close()