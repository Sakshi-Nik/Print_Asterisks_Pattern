# Task1: Print a square of Asterisks
n=5
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()

# Task2:Print a right angled triangle
n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

# Task3: Print an Inverted Right-Angled Triangle
n = 5
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# Task4:Print a Pyramid
n = 5
for i in range(1, n + 1):
    print(" " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

# Task5: Print a Diamond
n = 5

for i in range(1, n + 1):
    print(" " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

for i in range(n - 1, 0, -1):
    print(" " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

# Task6:Number Pyramid
n = 4
for i in range(1, n + 1):
    print(" " * (n - i), end="")
    for j in range(i):
        print(i, end=" ")
    print()

# Task7:Pascal's Triangle
n = 5
for i in range(n):
    print(" " * (n - i - 1), end="")
    val = 1
    for j in range(i + 1):
        print(val, end=" ")
        val = val * (i - j) // (j + 1)
    print()


# Task8:Hollow square
n = 5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


# Task9: Hourglass Pattern
n = 4
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))

for i in range(2, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))



# Task 10: Zig-Zag Pattern
n = 5
cols = 3 * n

for i in range(n):
    for j in range(cols):
        if (i + j == n-2) or (j-i == n-2) or (i+j == 3*n-4) or (j-i==3*n-4):
            print("*", end="")
        else:
            print(" ", end="")
    print()
