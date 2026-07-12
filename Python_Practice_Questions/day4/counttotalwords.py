file_name = input("Enter file name: ")

file = open(file_name, "r")

data = file.read()

words = data.split()

print("Total words:", len(words))

file.close()