numbers = [10, 20, 10, 30, 20, 10]

visited = []

for num in numbers:
    if num not in visited:
        count = 0

        for x in numbers:
            if x == num:
                count = count + 1

        print(num, "appears", count, "times")

        visited.append(num)