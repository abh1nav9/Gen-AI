x = 15
y = 20

# 1. Simple if statement
if x < y:
    print("x is less than y")

# 2. if-else statement
if x > y:
    print("x is greater than y")
else:
    print("x is not greater than y")

# 3. if-elif-else ladder
if x > y:
    print("x is greater than y")
elif x == y:
    print("x and y are equal")
else:
    print("x is less than y")

# 4. Nested if
num = 42
if num > 0:
    print("num is positive")
    if num % 2 == 0:
        print("num is even")
    else:
        print("num is odd")
else:
    print("num is non-positive")

# 5. Short-hand if
if x < y: print("x < y (short-hand if)")

# 6. Short-hand if-else (ternary operator)
result = "x is smaller" if x < y else "x is greater or equal"
print(result)

# 7. Multiple conditions with logical operators
age = 19
if age >= 18 and age < 60:
    print("You are an adult")
elif age >= 60:
    print("You are a senior citizen")
else:
    print("You are a minor")
