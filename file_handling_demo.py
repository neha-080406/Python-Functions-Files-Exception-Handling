file = open("notes.txt","w")

file.write("Hello Neha")

file.close()

file = open("notes.txt","r")

print(file.read())

file.close()
