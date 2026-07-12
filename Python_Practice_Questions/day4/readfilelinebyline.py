file_name = input("Enter file name: ")

file = open(file_name, "r")

for line in file:
    print(line, end="")

file.close()