# Creating a tuple
#tuples are immutable they can not be changed after creation
fruits = ("Apple", "Banana", "Mango", "Orange")

print("Original tuple:", fruits)

# Accessing elements
print("First fruit:", fruits[0])
print("Third fruit:", fruits[2])
print()

# Updating a tuple
# Tuples cannot be directly updated.
# We can create a new tuple instead.
fruits = ("Apple", "Grapes", "Mango", "Orange")
print("After updating:", fruits)
print()

# Adding an element
# Tuples cannot be directly extended.
# We can create a new tuple.
fruits = fruits + ("Pineapple",)
print("After adding:", fruits)
print()

# Deleting an element
# We cannot delete an individual element directly.
# We can create a new tuple without that element.
fruits = fruits[:2] + fruits[3:]
print("After deleting:", fruits)
print()

# Deleting the complete tuple
del fruits

print("Tuple deleted successfully")