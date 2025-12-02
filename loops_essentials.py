"""
==========================================
LOOPS ESSENTIALS - COMPLETE GUIDE
==========================================
Loops allow us to execute a block of code multiple times.
Python has two types of loops: for loop and while loop.
"""

# ========== 1. FOR LOOP ==========
"""
FOR LOOP: Used to iterate over a sequence (list, tuple, string, dict, set)
Syntax: for variable in sequence:
            code block
"""

# Example 1: For loop with list
print("--- FOR LOOP WITH LIST ---")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
# Output: apple, banana, cherry (each on new line)

# Example 2: For loop with range()
print("\n--- FOR LOOP WITH RANGE ---")
for i in range(5):  # range(5) generates 0,1,2,3,4
    print(i)
# Output: 0, 1, 2, 3, 4

# Example 3: For loop with range(start, stop, step)
print("\n--- FOR LOOP WITH RANGE(START, STOP, STEP) ---")
for i in range(1, 10, 2):  # Start=1, Stop=10, Step=2
    print(i)
# Output: 1, 3, 5, 7, 9

# Example 4: For loop with string
print("\n--- FOR LOOP WITH STRING ---")
text = "Python"
for char in text:
    print(char)
# Output: P, y, t, h, o, n (each on new line)

# Example 5: For loop with enumerate()
print("\n--- FOR LOOP WITH ENUMERATE (INDEX & VALUE) ---")
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(f"Index: {index}, Color: {color}")
# Output: Index: 0, Color: red
#         Index: 1, Color: green
#         Index: 2, Color: blue

# Example 6: For loop with dictionary
print("\n--- FOR LOOP WITH DICTIONARY ---")
person = {"name": "John", "age": 25, "city": "NYC"}
for key, value in person.items():
    print(f"{key}: {value}")
# Output: name: John, age: 25, city: NYC

# Example 7: Nested for loop
print("\n--- NESTED FOR LOOP ---")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"i={i}, j={j}", end="  ")
    print()  # New line after inner loop


# ========== 2. WHILE LOOP ==========
"""
WHILE LOOP: Executes a block of code as long as condition is True
Syntax: while condition:
            code block
"""

# Example 1: Basic while loop
print("\n--- WHILE LOOP BASIC ---")
count = 0
while count < 5:
    print(count)
    count += 1
# Output: 0, 1, 2, 3, 4

# Example 2: While loop with condition
print("\n--- WHILE LOOP WITH CONDITION ---")
num = 10
while num > 0:
    print(num)
    num -= 2
# Output: 10, 8, 6, 4, 2

# Example 3: While loop with user input (simulation)
print("\n--- WHILE LOOP PATTERN ---")
password = ""
attempts = 0
max_attempts = 3
# This simulates a login scenario (not executing actual input)
# while attempts < max_attempts:
#     password = input("Enter password: ")
#     if password == "correct":
#         print("Access granted!")
#         break
#     attempts += 1


# ========== 3. BREAK STATEMENT ==========
"""
BREAK: Terminates the loop immediately and exits
Used to exit a loop before it finishes naturally
"""

# Example 1: Break in for loop
print("\n--- BREAK IN FOR LOOP ---")
for i in range(10):
    if i == 5:
        break
    print(i)
# Output: 0, 1, 2, 3, 4 (stops when i=5)

# Example 2: Break in while loop
print("\n--- BREAK IN WHILE LOOP ---")
count = 0
while count < 10:
    if count == 3:
        break
    print(count)
    count += 1
# Output: 0, 1, 2

# Example 3: Break with nested loop
print("\n--- BREAK IN NESTED LOOP ---")
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(f"i={i}, j={j}")
# Only breaks inner loop, not outer


# ========== 4. CONTINUE STATEMENT ==========
"""
CONTINUE: Skips the current iteration and jumps to the next iteration
Used to skip certain values
"""

# Example 1: Continue in for loop
print("\n--- CONTINUE IN FOR LOOP ---")
for i in range(5):
    if i == 2:
        continue
    print(i)
# Output: 0, 1, 3, 4 (skips 2)

# Example 2: Continue in while loop
print("\n--- CONTINUE IN WHILE LOOP ---")
count = 0
while count < 5:
    count += 1
    if count == 3:
        continue
    print(count)
# Output: 1, 2, 4, 5

# Example 3: Continue with condition
print("\n--- CONTINUE WITH CONDITION ---")
for num in range(1, 6):
    if num % 2 == 0:  # Skip even numbers
        continue
    print(num)
# Output: 1, 3, 5 (odd numbers only)


# ========== 5. PASS STATEMENT ==========
"""
PASS: Does nothing, acts as placeholder
Used when a statement is required syntactically but no action is needed
"""

# Example 1: Pass in for loop
print("\n--- PASS STATEMENT ---")
for i in range(3):
    pass  # Placeholder, does nothing

# Example 2: Pass with condition
for i in range(5):
    if i == 2:
        pass  # Placeholder for future code
    else:
        print(i)
# Output: 0, 1, 3, 4


# ========== 6. ELSE WITH LOOPS ==========
"""
ELSE: Executes when loop completes normally (without break)
Doesn't execute if loop is terminated by break
"""

# Example 1: Else with for loop
print("\n--- ELSE WITH FOR LOOP ---")
for i in range(3):
    print(i)
else:
    print("Loop completed successfully!")
# Output: 0, 1, 2, Loop completed successfully!

# Example 2: Else with break (doesn't execute)
print("\n--- ELSE WITH FOR LOOP AND BREAK ---")
for i in range(5):
    if i == 2:
        print("Breaking!")
        break
    print(i)
else:
    print("This won't print because of break")
# Output: 0, 1, Breaking!

# Example 3: Else with while loop
print("\n--- ELSE WITH WHILE LOOP ---")
count = 0
while count < 3:
    print(count)
    count += 1
else:
    print("While loop completed!")
# Output: 0, 1, 2, While loop completed!


# ========== 7. LOOP CONTROL PATTERNS ==========
"""
Common patterns used in loops
"""

# Pattern 1: Counter increment
print("\n--- PATTERN: COUNTER INCREMENT ---")
total = 0
for i in range(1, 6):
    total += i
print(f"Sum: {total}")
# Output: Sum: 15

# Pattern 2: Filtering
print("\n--- PATTERN: FILTERING ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = []
for num in numbers:
    if num % 2 == 0:
        evens.append(num)
print(f"Even numbers: {evens}")
# Output: Even numbers: [2, 4, 6, 8, 10]

# Pattern 3: Finding element
print("\n--- PATTERN: FINDING ELEMENT ---")
search_list = [10, 20, 30, 40, 50]
search_value = 30
found = False
for item in search_list:
    if item == search_value:
        found = True
        break
print(f"Found: {found}")
# Output: Found: True

# Pattern 4: Transformation
print("\n--- PATTERN: TRANSFORMATION ---")
numbers = [1, 2, 3, 4, 5]
squared = []
for num in numbers:
    squared.append(num ** 2)
print(f"Squared: {squared}")
# Output: Squared: [1, 4, 9, 16, 25]

# Pattern 5: Nested iteration with multiple sequences
print("\n--- PATTERN: NESTED ITERATION ---")
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()
# Output: 1 2 3
#         4 5 6
#         7 8 9


# ========== 8. LIST COMPREHENSION (Alternative to Loops) ==========
"""
LIST COMPREHENSION: Concise way to create lists using loops
Syntax: [expression for item in sequence if condition]
"""

# Example 1: Simple list comprehension
print("\n--- LIST COMPREHENSION BASIC ---")
squares = [x**2 for x in range(5)]
print(f"Squares: {squares}")
# Output: Squares: [0, 1, 4, 9, 16]

# Example 2: List comprehension with condition
print("\n--- LIST COMPREHENSION WITH CONDITION ---")
evens = [x for x in range(10) if x % 2 == 0]
print(f"Evens: {evens}")
# Output: Evens: [0, 2, 4, 6, 8]

# Example 3: List comprehension with transformation
print("\n--- LIST COMPREHENSION WITH TRANSFORMATION ---")
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(f"Upper case: {upper_words}")
# Output: Upper case: ['HELLO', 'WORLD', 'PYTHON']


# ========== 9. COMPARISON TABLE ==========
"""
LOOP TYPE        WHEN TO USE                          EXAMPLE
for             Iterating fixed number of times      for i in range(5)
for             Iterating through collection         for item in list
while           Condition-based iteration            while x > 0
break           Exit loop early                      if error: break
continue        Skip to next iteration               if skip: continue
pass            Placeholder                          if x: pass
else            Execute after normal completion      for x in y: ... else: ...
list comp.      Create new list from existing one    [x*2 for x in list]
"""

print("\n=== LOOPS ESSENTIALS COMPLETED ===")
