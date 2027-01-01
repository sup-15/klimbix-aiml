goal1 = input("Goal 1: ")
goal2 = input("Goal 2: ")
goal3 = input("Goal 3: ")

with open("goals.txt", "w") as file:
    file.write("1. " + goal1 + "\n")
    file.write("2. " + goal2 + "\n")
    file.write("3. " + goal3 + "\n")

with open("goals.txt", "r") as file:
    content = file.read()
    
print(content)
