def printHourglass(n):

    # Upper half
    for i in range(n):
        print(" " * i + "*" * (2 * (n - i) - 1))

    # Lower half
    for i in range(n - 2, -1, -1):
        print(" " * i + "*" * (2 * (n - i) - 1))


printHourglass(4)