with open("file.txt","w") as file:
    file.write("hello world")
with open("file.txt","r") as file:
    print(file.read())
with open("file.txt","a") as file:
    file.write("python programming")