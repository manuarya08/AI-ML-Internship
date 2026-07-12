import os

path = input("Enter directory path: ")

files = os.listdir(path)

print(files)