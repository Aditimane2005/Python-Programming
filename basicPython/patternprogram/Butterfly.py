
rows = 5

# Upper Part
for i in range(1, rows + 1):
    print("*" * i + " " * (2 * (rows - i)) + "*" * i)

# Lower Part
for i in range(rows - 1, 0, -1):
    print("*" * i + " " * (2 * (rows - i)) + "*" * i)