# Lesson 2: List, Dictionary and Set Comprehension

# 1. List comprehension
numbers = [1, 2, 3, 4, 5]
squares = [x*x for x in numbers]
print("List of squares:", squares)

# 2. Dictionary comprehension
square_dict = {x: x*x for x in numbers}
print("Dictionary of squares:", square_dict)

# 3. Set comprehension
square_set = {x*x for x in numbers}
print("Set of squares:", square_set)

# 4. List comprehension with if condition
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print("Even numbers:", even_numbers)

# 5. Cubes using list comprehension
cubes = [x**3 for x in numbers]
print("Cubes:", cubes)