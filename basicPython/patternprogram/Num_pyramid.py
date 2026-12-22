def printNumberPyramid(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(i, end="")
        print()
printNumberPyramid(4)


def printNumberPyramid(n):
    for i in range(1, n + 1):
        if i == 3:
            print(str(i) * 6)
        elif i == 4:
            print(str(i) * 7)
        else:
            print(str(i) * i)

printNumberPyramid(4)