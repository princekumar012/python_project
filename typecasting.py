# Typecasting in Python
# What is Typecasting?
# Typecasting is the process of converting one data type to another.
# Python provides built-in functions for typecasting:
# int(): Converts to integer.
# float(): Converts to float.
# str(): Converts to string.
# bool(): Converts to boolean.

a = 34
b = "34"
d = 223

print(a)
print(type(a))

print(b)
print(type(b))

#Convert b to an integer
c = int(b)
print(c)
print(type(c))

#Convert d to an string
e = str(d)
print(e)
print(type(e))

# Convert string to integer
num_str = "10"
num_int = int(num_str)
print(num_int)  # Output: 10
print(type(num_str))

# Convert integer to string
num = 25
num_str = str(num)
print(num_str)  # Output: "25"
print(type(num_str))

# Convert float to integer
pi = 3.14
pi_int = int(pi)
print(pi_int)   # Output: 3
print(type(pi_int))




