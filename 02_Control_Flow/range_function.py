# range() function examples

# 1. Simple range
print("range(5):")
for i in range(5):
    print(i)

print("\n----------------")

# 2. range(start, stop)
print("range(2, 7):")
for i in range(2, 7):
    print(i)

print("\n----------------")

# 3. range(start, stop, step)
print("range(1, 10, 2):")
for i in range(1, 10, 2):
    print(i)

print("\n----------------")

# 4. Reverse range
print("Reverse range:")
for i in range(10, 0, -1):
    print(i)


# range():
# - range(start, stop, step)
# - stop value include nahi hoti
# - Mostly loops ke saath use hota hai
# - Memory efficient hota hai
