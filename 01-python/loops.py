# 1. For loop over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("Fruit:", fruit)

# 2. For loop with range
for i in range(5):
    print("Range value:", i)

# 3. While loop
count = 0
while count < 5:
    print("Count:", count)
    count += 1

# 4. Nested loops
for i in range(1, 4): # from 1 to 4 -> 1, 2, 3
    for j in range(1, 4):
        print(f"i={i}, j={j}")

# 5. Break statement
for num in range(10):
    if num == 5:
        print("Breaking at 5")
        break
    print(num)

# 6. Continue statement
for num in range(5):
    if num == 2:
        print("Skipping 2")
        continue
    print(num)

# 7. Pass statement (placeholder)
for num in range(3):
    if num == 1:
        pass  # to be implemented later
    else:
        print(num)

# 8. While loop with else
n = 3
while n > 0:
    print("n is", n)
    n -= 1
else:
    print("Loop finished (no break)")

# 9. For loop with else
for i in range(3):
    print("i:", i)
else:
    print("For loop completed")
