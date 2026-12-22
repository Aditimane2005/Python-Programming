def printzigzag(n):
    for i in range(n):
        for j in range(4 * n - 3):

            if (j == n - 1 - i or
                j == n - 1 + i or
                j == 3 * n - 3 - i or
                j == 3 * n - 3 + i):

                print("*", end="")
            else:
                print(" ", end="")

        print()


printzigzag(5)