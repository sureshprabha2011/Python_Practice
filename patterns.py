# Pattern 1: Ampersand pattern
n = int(input("Enter a number for & pattern: "))

for i in range(n, 0, -1):
    for j in range(i):
        print("&", end="")
    print()


# Pattern 2: Number pattern
n = int(input("Enter a number between 0-9: "))

for i in range(1, n + 1):
    for j in range(i):
        print(i, end="")
    print()


# Pattern 3: Hash pattern
n = int(input("Enter a number for # pattern: "))

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(i):
        print("#", end="")
    print()