"""
Topic: Variables and Objects

Concepts:
- Variable assignment
- Object references
- Mutable and immutable objects
- Aliasing
- Shallow copying
- Object identity

Purpose:
Understand how Python variables refer to objects
and how changes to mutable objects behave.
"""


# ==================================================
# 1. VARIABLE ASSIGNMENT
# ==================================================
# Creating variables
project_name = "Python Engineering Lab"
version = 1.0
is_active = True

# Displaying variables
print("Project:", project_name)
print("Version:", version)
print("Active:", is_active)

# Checking Types of the Variables
print("Project:", type(project_name))
print("Version", type(version))
print("Active", type(is_active))

# ==================================================
# 2. OBJECT REFERENCES AND ALIASING
# ==================================================
# Two variables referencing the same list - is called Aliasing
first_list = [1, 2, 3]
second_list = first_list

# Modify the list through the second variable
second_list.append(4)

print("First list:", first_list)
print("Second list:", second_list)

# Check whether both variables reference the same object, 'is' checks if both vars referencing to same object or not
print("Same object:", first_list is second_list)

# ==================================================
# 3. MUTABLE VS IMMUTABLE OBJECTS
# ==================================================
# Mutable object: list, dict, set (Data can be modified)
my_list = [1, 2, 3]
my_list.append(4)

print("Mutable:", my_list)


# Immutable object: string, int, float, tuple, bool (Data cannot be modified, but reassigned)
my_string = "Python"
my_string = my_string + " Developer"

print("Immutable:", my_string)

# ==================================================
# 4. COPYING LISTS
# ==================================================
# Creating an independent copy of a list

original = [10, 20, 30]
copied = original.copy()

# Modify the copied list
copied.append(40)

print("Original:", original)
print("Copied:", copied)

print("Same object:", original is copied)

# ==================================================
# 5. OBJECT IDENTITY VS EQUALITY
# ==================================================
# Two separate lists with the same values
a = [1, 2, 3]
b = [1, 2, 3]

# Two variables referencing the same list
c = a

print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)

# ==================================================
# 6. PRACTICAL EXERCISES
# ==================================================
first = [10, 20, 30]
second = first

second[0] = 99

print(first) # [99, 20, 30]
print(second) # [99, 20, 30]

# ==================================================
original = [1, 2, 3]
duplicate = original.copy()

duplicate.append(4)

print(original) # [1, 2, 3]
print(duplicate) # [1, 2, 3, 4]
print(original is duplicate) # False

# ==================================================
x = [5, 10]
y = [5, 10]
z = x

print(x == y) # True
print(x is y) # False
print(x is z) # True