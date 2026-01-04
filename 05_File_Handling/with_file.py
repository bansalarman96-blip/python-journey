# Using with statement (auto close file)

with open("data.txt", "r") as file:
    content = file.read()
    print(content)
