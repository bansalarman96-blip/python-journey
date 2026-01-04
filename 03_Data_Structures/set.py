# Set example
# Set unordered hota hai
# Set me duplicate values nahi hoti

numbers = {1, 2, 3, 4, 4, 5}

print(numbers)   # duplicate 4 remove ho jayega

# Add element
numbers.add(6)
print("After add:", numbers)

# Remove element
numbers.remove(3)
print("After remove:", numbers)

# Set operations
a = {1, 2, 3}
b = {3, 4, 5}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
     

# SET:
# - No duplicate values
# - Unordered
# - Mutable
# - Used for unique data
