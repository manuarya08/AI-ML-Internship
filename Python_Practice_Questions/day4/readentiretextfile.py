file_name = input("Enter file name: ")

file = open(file_name, "r")

data = file.read()

print(data)

file.close()