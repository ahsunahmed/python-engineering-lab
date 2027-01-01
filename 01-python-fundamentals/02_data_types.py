"""
Topic: Python Data Types

Concepts:
- Numeric types: int, float, complex
- Strings: str
- Boolean: bool
- Collection types: list, tuple, set, dict
- Type checking: type(), isinstance()
- Type conversion

Purpose:
Understand Python's built-in data types,
their characteristics, and how to use them.
"""


# ==================================================
# 1. NUMERIC TYPES
# ==================================================
# Integers
age = 25
quantity = -10

# Floating-point numbers
price = 19.99
temperature = 36.5

# Complex numbers
number = 2 + 3j

print("\n===========================")
print("Numeric Types")
print("===========================")
print(type(age))
print(type(price))
print(type(number))

# ==================================================
# 2. STRINGS
# ==================================================
# String creation
first_name = "John"
last_name = 'Smith'

# String concatenation
full_name = first_name + " " + last_name

print("\n===========================")
print("Strings")
print("===========================")
# String length
print(full_name)
print(len(full_name))

# Accessing individual characters
print(full_name[0])
print(full_name[-1])


print("\n===========================")
print("Strings Methods")
print("===========================")
message = "  Python Developer  "

print(message.strip())       # Remove surrounding whitespace
print(message.lower())       # Convert to lowercase
print(message.upper())       # Convert to uppercase
print(message.replace("Python", "Backend"))
print(message.startswith("  Python")) # checks if it starts with a specific term
print(message.endswith("  ")) # checks if it ends with a specific term


print("\n===========================")
print("f-strings")
print("===========================")
name = "Alex"
age = 25
role = "Python Developer"

introduction = f"My name is {name}, I am {age} years old, and I work as a {role}."

print(introduction)

print("\n===========================")
print("f-strings decimal formatting")
print("===========================")
price = 19.99

print(f"Price: {price}")
print(f"Price: {price:.1f}") # 20.0


print("\n===========================")
print("Indexing and Slicing")
print("===========================")
language = "Python"

print(language[0])      # P
print(language[-1])     # n

print(language[0:3])    # Pyt
print(language[2:])     # thon
print(language[:4])     # Pyth

print(language[::-1])  # nohtyP


# ==================================================
# 3. BOOLEAN
# ==================================================
print("\n===========================")
print("Boolean")
print("===========================")
# Boolean values
is_active = True
is_admin = False

print(type(is_active))
print(type(is_admin))

# Comparison expressions
age = 25

print(age >= 18)
print(age < 18)
print(age == 25)

"""
Truthy: A value that Python evaluates as True in a Boolean context.
Falsy: A value that Python evaluates as False in a Boolean context.

Common falsy values:
- False
- None
- 0
- 0.0
- ""
- []
- {}
- set()

Most other values are Truthy
"""
username = ""

if username: # Falsy
    print("Username provided")
else:
    print("Username is missing")

username = "My profile name"

if username: # Truthy
    print("Username provided")
else:
    print("Username is missing")

# ==================================================
# 4. COLLECTION TYPES
# ==================================================
print("\n===========================")
print("Collection Types")
print("===========================")

# List - Mutable
languages = ["Python", "Java", "JavaScript"]

print(len(languages)) # returns how many elements in the list

# Insert at a specific position
languages.insert(1, "C++")

# Add a single item
languages.append("PHP")

# Add multiple items
languages.extend(["Go", "Rust"])

# Remove an item
languages.remove("Java")

# Remove and return the last item
removed = languages.pop()

print("Languages:", languages)
print("Removed:", removed)

# Check membership
print("Python" in languages) # Gives Boolean value
print("PHP" in languages)

print("\n=======================")
print("Iteration over list")
print("=======================")
languages = ["Python", "Java", "Go"]

# for loop
for language in languages:
    print(language)

# enumerate - if we need index as well
for index, language in enumerate(languages):
    print(index, "->", language)

# Tuples - Immutable

# Creating a tuple
coordinates = (23.8103, 90.4125)

# Accessing elements
print(coordinates[0])
print(coordinates[1])

# Tuple length
print(len(coordinates))

# Checking membership
print(23.8103 in coordinates)

# Set - Collection of Unique values and it is Mutable

# Creating a set
languages = {"Python", "Java", "Python", "Go", "PHP"}

print(languages)

# Adding an element
languages.add("Rust")

# Removing an element
languages.remove("Java") # Raises Error if "Java" doesn't exist
languages.discard("Java") # No Error Raised even if "Java doesn't exist"
languages.update({"C#", "Dart"})

# Checking membership
print("Python" in languages)

print(languages)

# Dictionary - Mutable, Unordered, but key-based
# Creating a dictionary
user = {
    "name": "Alex",
    "age": 25,
    "role": "Python Developer"
}

# Accessing values
print(user["name"])
print(user["age"])

# Adding a new key-value pair
user["country"] = "Bangladesh"

# Updating a value
user["age"] = 26

# Removing a key-value pair
user.pop("role")

print(user)
print(user.keys()) # returns only keys
print(user.values()) # returns only values
print(user.popitem()) # removes last item
print(user.get("name")) # returns value by key
print(user.items()) # returns in key-value pair format

# ==================================================
# 5. TYPE CHECKING
# ==================================================
name = "Batman"
age = 24
height = 160.0 
dumb = False
hobby = ['bat', 'chicken', 'beef']

print(type(name))
print(type(age))
print(type(height))
print(type(dumb))
print(type(hobby))

# Checks if a data is an instance of a particular data type
print(isinstance(name, str))
print(isinstance(dumb,int))
print(isinstance(dumb,bool))
print(isinstance(hobby,str))

# ==================================================
# 6. TYPE CONVERSION
# ==================================================
# Explicit Type Conversion
number1 = int("12") # str to int
# number2 = int("12.5") # will raise error, as int cannot directly convert a float string to directly int
number3 = float("12.5") # str to float
number4 = float(125) # int to float
bool1 = bool(number1) # true
bool2 = bool("False") # true - as having non-empty str
bool3 = bool(0) # False
string1 = str(bool1) # bool to str: "True"
string2 = str(False) # bool to str: "False"

print(string1)
print(string2)

print(type(string1))
print(type(string2))


# ==================================================
# 7. PRACTICAL EXERCISES
# ==================================================
"""
Exercise 1 — Employee Profile
Create a Python program that stores and displays an employee's information.

Requirements:
1. Store the employee's name as a string.
2. Store their age as an integer.
3. Store their monthly salary as a float.
4. Store whether they are currently active as a Boolean.
5. Store their skills in a list.
6. Store their employee details in a dictionary.
7. Print the employee's name, age, salary and skills.
8. Print the data type of each original variable using type().
"""

# Exercise 1: Employee Profile

# Taking Input
# employee_name = input("Enter Employee name: ")
# employee_age = int(input("Enter Age: "))
# monthly_salary = float(input("Enter Monthly Salary: "))

# active_input = input("Enter [1] for Yes / [0] for No: ")
# active_status = active_input == "1"

# skills_count = int(input("How many skills do you have? "))

# skills = [
#     input(f"Enter your skill {i + 1}: ")
#     for i in range(skills_count)
# ]

# # Storing Employee Data
# profile = {
#     "name": employee_name,
#     "age": employee_age,
#     "salary": monthly_salary,
#     "status": active_status,
#     "skillset": skills
# }

# # Printing Employee Data
# for key, value in profile.items():
#     if isinstance(value, list):
#         print(f"{key.capitalize()}:")
#         for skill in value:
#             print(f"- {skill}")
#     else:
#         print(f"{key.capitalize()}: {value}")

# # Printing Data Types
# print("\nData Types:")

# for key, value in profile.items():
#     print(f"{key}: {type(value)}")


# Exercise 2
"""
Perform these operations:
1. Print the name of every employee.
2. Print employees whose age is greater than 25.
3. Collect all employee skills into a single list.
4. Remove duplicate skills using a set.
5. Print the total number of unique skills.
6. Check whether "Python" exists in the unique skills collection.
"""
# # Dataset
# employees = [
#     {"name": "Alex", "age": 25, "skills": ["Python", "SQL"]},
#     {"name": "Sarah", "age": 28, "skills": ["Java", "Python"]},
#     {"name": "John", "age": 24, "skills": ["JavaScript", "HTML"]},
#     {"name": "David", "age": 30, "skills": ["Python", "Docker"]}
# ]

# # Extracting names in list format
# names = [i['name'] for i in employees]
# # Extracting ages in list format
# ages = [i['name'] for i in employees if i['age']>25]
# # Extracting skills in single dimensional list format
# all_skills = [item for i in employees for item in i['skills']]
# # List to Set conversion
# unique_skills = set(all_skills)
# # Name Printing
# print("Name:")
# for i in names:
#     print(f"- {i}")
# # Age Printing
# print("Ages:")
# for i in ages:
#     print(f"- {i}")
# # Unique Skills count printing
# print(f"Total Unique Skills: {len(unique_skills)}")
# # Python Existence Status
# if "Python" in unique_skills:
#     print("Yes, Python Exists")
# else:
#     print("Python does not exist")


"""
Exercise 3 — Input Validation
Scenario: You're building a registration system. Users must be between 18 and 60 years old to register.

Requirements
1. Ask the user to enter their age.
2. Convert the input into an integer.
3. Check whether the age is between 18 and 60, inclusive.
4. Print Eligible or Not eligible.
5. If the user enters something that isn't a valid integer, display Invalid age. Please enter a number. instead of crashing.
"""
try:
    age_status = "Eligible" if (18 <= int(input("Enter your age:")) <= 60) else "Not Eligible"
    print(f"Status: {age_status}")
except ValueError:
    print("Invalid Age! Please, enter a number.")

