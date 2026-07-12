file = open("personal_info.txt", "w")

name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")

file.write("Name: " + name + "\n")
file.write("Age: " + age + "\n")
file.write("City: " + city + "\n")

file.close()

print("Information saved successfully")