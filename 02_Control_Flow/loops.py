# for loop
for i in range(1, 6):
    print("For loop:", i)

# while loop
count = 1
while count <= 5:
    print("While loop:", count)
    count += 1

# BREAK example
print("Break example:")
for i in range(1, 11):
    if i == 6:
        print("Loop stopped at", i)
        break
    print(i)

print("\n-----------------\n")

# CONTINUE example
print("Continue example:")
for i in range(1, 11):
    if i == 6:
        print("Skipping", i)
        continue
    print(i)
