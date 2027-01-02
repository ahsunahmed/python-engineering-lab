"""
Topic: Python Operators and Expressions

Concepts:
- Arithmetic operators
- Comparison operators
- Logical operators
- Assignment operators
- Membership operators
- Identity operators
- Bitwise operators
- Operator precedence and associativity
- Expressions

Purpose:
Understand how Python operators work,
how expressions are evaluated, and how
to use them in practical applications.
"""


# ==================================================
# 1. ARITHMETIC OPERATORS
# ==================================================
# Addition
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# ==================================================
# 2. COMPARISON OPERATORS
# ==================================================
a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# ==================================================
# 3. LOGICAL OPERATORS
# ==================================================
# and - becomes true if all conditions are true

# or - becomes true if at least one condition is true

# not - reverses a boolean value

# Short-circuit Evaluation - is a Python behavior where Python stops checking after first check if it is true

# ==================================================
# 4. ASSIGNMENT OPERATORS
# ==================================================
'''
Operator	Equivalent expression
+=	        x = x + value
-=	        x = x - value
*=	        x = x * value
/=	        x = x / value
//=         x = x // value
%=	        x = x % value
**=	        x = x ** value
'''

# ==================================================
# 5. MEMBERSHIP OPERATORS
# ==================================================
'''
Two operators: in and not in

in - checks if something available in something
not in - checks if something not available in something
-------------------------------------------------------------------------------
Examples:
tools = ["python", "jupyter", "pandas"]

if "python" in tools:
    print("Available")
else:
    print("Not Available")

*It is case-sensitive*
print("Python" in tools) # False
-------------------------------------------------------------------------------
# Works with string and substring as well
server_name = "production-web-server"

print("production" in server_name)  # True
print("database" in server_name)    # False
--------------------------------------------------------------------------------
# Usage in dictionary
This is important: membership checks dictionary keys, not values.
server = {
    "hostname": "web-01",
    "ip": "192.168.1.10",
    "status": "active"
}

print("hostname" in server)  # True
print("active" in server)    # False
print("active" in server.values())  # True


'''

# ==================================================
# 6. IDENTITY OPERATORS
# ==================================================
# Identity operators:
# - is
# - is not
#
# They check whether two variables refer to the same object.
#
# Difference:
# ==      compares values
# is      compares object identity
# !=      compares values for inequality
# is not  checks different object identity

first = [1, 2, 3]
second = [1, 2, 3]
third = first

print(first == second)      # True
print(first is second)      # False
print(first is third)       # True
print(first is not second)  # True

# Recommended use: checking for None

server_status = None

if server_status is None:
    print("Server status is not available.")

# ==================================================
# 7. BITWISE OPERATORS
# ==================================================
# ==================================================
# 7. BITWISE OPERATORS
# ==================================================

# Bitwise operators work on the binary representation of integers.
#
# &   Bitwise AND
# |   Bitwise OR
# ^   Bitwise XOR
# ~   Bitwise NOT
# <<  Left shift
# >>  Right shift


# Basic examples

a = 5  # 0101
b = 3  # 0011

print(a & b)   # 1  -> 0001
print(a | b)   # 7  -> 0111
print(a ^ b)   # 6  -> 0110
print(~a)      # -6
print(a << 1)  # 10
print(a >> 1)  # 2


# Practical example: Permission flags

READ = 1 << 0       # 001
WRITE = 1 << 1      # 010
EXECUTE = 1 << 2    # 100

# Combine permissions
permissions = READ | WRITE

# Check permissions
print("Can read:", bool(permissions & READ))
print("Can write:", bool(permissions & WRITE))
print("Can execute:", bool(permissions & EXECUTE))

# Enable a permission
permissions |= EXECUTE

# Disable a permission
permissions &= ~WRITE

# Toggle a permission
permissions ^= EXECUTE


# ==================================================
# 8. OPERATOR PRECEDENCE AND ASSOCIATIVITY
# ==================================================
# ==================================================
# 8. OPERATOR PRECEDENCE AND ASSOCIATIVITY
# ==================================================

# Operator precedence determines which operator is
# evaluated first in an expression.

# Common precedence order (higher to lower):
#
# 1. ()                  Parentheses
# 2. **                  Exponentiation
# 3. +x, -x, ~x          Unary operators
# 4. *, /, //, %         Multiplication and division
# 5. +, -                Addition and subtraction
# 6. <<, >>              Bitwise shifts
# 7. &                   Bitwise AND
# 8. ^                   Bitwise XOR
# 9. |                   Bitwise OR
# 10. Comparisons        ==, !=, <, >, <=, >=, in, is
# 11. not                Logical NOT
# 12. and                Logical AND
# 13. or                 Logical OR


# Precedence example

result = 10 + 2 * 3 ** 2

print(result)  # 28

# Evaluation:
# 1. 3 ** 2 = 9
# 2. 2 * 9 = 18
# 3. 10 + 18 = 28


# Parentheses can change evaluation order

result = (10 + 2) * 3

print(result)  # 36


# Associativity:
# Determines evaluation direction when operators
# have the same precedence.

# Most arithmetic operators evaluate left to right.

result = 20 / 5 * 2

print(result)  # 8.0


# Exponentiation evaluates right to left.

result = 2 ** 3 ** 2

print(result)  # 512
# Equivalent to: 2 ** (3 ** 2)


# Practical example: Server memory usage

total_memory = 16384
used_memory = 12288

usage_percentage = (used_memory / total_memory) * 100

print(f"Memory usage: {usage_percentage}%")

# ==================================================
# 9. PRACTICAL EXERCISES
# ==================================================
# Exercise-1:
'''
Write a small Python program that calculates server resource usage.

Requirements:
1. Define total_memory = 16384 (MB).
2. Define used_memory = 12288 (MB).
3. Calculate available memory.
4. Calculate memory usage percentage.
5. Print both results with meaningful labels.
'''

# Solution
total_memory = 16384
used_memory = 12288

print(f"Available Memory: {total_memory - used_memory} (MB)")
print(f"Memory Usage Percentage: {(used_memory/total_memory)*100} %")



# Exercise-2
'''
Write a Python program that checks whether a server is operating within its acceptable temperature range.

Requirements:
1. server_temperature = 72
2. minimum_temperature = 18
3. maximum_temperature = 75
4. Check whether the temperature is within the range, including both boundaries.
5. Print the Boolean result.
6. Print a meaningful status message using an if-else statement.
'''

server_temperature = 72
minimum_temperature = 18
maximum_temperature = 75

temperature_status = minimum_temperature <= server_temperature <= maximum_temperature
print(temperature_status)

if temperature_status:
    print("Server is within the acceptable temperature range")
else:
    print("Warning! Server is out of acceptable temperature range")



# Exercise-3
tests_passed = True
server_available = True
security_check_passed = False
maintenance_mode = False

'''
Requirements:
1. Deployment is allowed only if tests pass, the server is available, and security checks pass.
2. Deployment must also be blocked during maintenance mode.
3. Calculate a Boolean variable named deployment_allowed.
4. Print the result.
5. Print an appropriate message using if-else.
Use and and not in your solution.
'''

deployment_allowed = tests_passed and server_available and security_check_passed and not maintenance_mode

print(deployment_allowed)
if deployment_allowed:
    print("Deployment is allowed!")
else:
    print("Deployment is not allowed")

# ---------------------------------------------------------------------------------------------------

'''
Exercise 4: User Permission Management
This exercise will test bitwise operators and membership operators in a practical scenario.

Requirements:
1. Define three permission flags:
   - READ = 1
   - WRITE = 2
   - EXECUTE = 4
2. Start with READ and WRITE permissions enabled.
3. Check whether the user has READ permission.
4. Check whether the user has EXECUTE permission.
5. Enable EXECUTE permission without removing existing permissions.
6. Disable WRITE permission without removing other permissions.
7. Print the final permission values and their status.
'''

READ = 1
WRITE = 2
EXECUTE = 4

permissions = READ | WRITE

print(f"User has READ Permission: {bool(permissions & READ)}")
print(f"User has EXECUTE Permission: {bool(permissions & EXECUTE)}")

# Enabling EXECUTE Permission
permissions |= EXECUTE

# Disabling WRITE Permission
permissions &= ~WRITE

# Final Permission Status
print(f"User has READ Permission: {bool(permissions & READ)}")
print(f"User has WRITE Permission: {bool(permissions & WRITE)}")
print(f"User has EXECUTE Permission: {bool(permissions & EXECUTE)}")

# Membership Operator checking
supported_permissions = ["READ", "WRITE", "EXECUTE"]
requested_permission = "DELETE"

if requested_permission in supported_permissions:
    print("Permission is supported.")
else:
    print("Unsupported permission.")

# -----------------------------------------------------------------------------------------
'''
Exercise 5: Operator Precedence and Expressions
Write a Python program that calculates a deployment readiness score.

Requirements:
1. Define:
   - test_score = 85
   - security_score = 90
   - performance_score = 75
2. Calculate the average score.
3. Calculate a weighted score:
   - Tests: 40%
   - Security: 35%
   - Performance: 25%
4. Determine whether deployment is approved:
   - Weighted score must be at least 80.
   - Security score must be at least 85.
5. Print the average, weighted score, and deployment decision.
'''

test_score = 85
security_score = 90
performance_score = 75

Tests = 40 / 100
Security = 35 / 100
Performance = 25 / 100

avg_score = (test_score + security_score + performance_score) / 3

weighted_score = (
    test_score * Tests
    + security_score * Security
    + performance_score * Performance
)

print(f"Average Score: {avg_score:.3f}")
print(f"Weighted Score: {weighted_score:.3f}")

deployment_approved = weighted_score >= 80 and security_score >= 85

print("Deployment Status:", deployment_approved)