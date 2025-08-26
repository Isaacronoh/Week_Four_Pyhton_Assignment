with open("names.txt", "w") as file:
    file.write("James,Peter,Ronny")


with open("names.txt", "r") as file:
    content = file.read()
    print("Initial content:", content)


with open("names.txt", "a") as file:
    file.write(",Yussuf")


try:
    with open("names.txt", "r") as file:
        new_version = file.read()
        print("New content:", new_version)
except FileNotFoundError:
    print("File not Found")
