# Creating a list
#list is mutable it can be changed after creation
fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Original list:", fruits)

# Accessing elements
print("First fruit:", fruits[0])
print("Third fruit:", fruits[2])

print()

# Updating an element
fruits[1] = "Grapes"
print("After updating:", fruits)

print()

# Adding an element
fruits.append("Pineapple")
print("After adding:", fruits)

print()

# Deleting an element
fruits.remove("Mango")
print("After deleting:", fruits)

print()
# Deleting an element using index
del fruits[0]
print("After deleting first element:", fruits)