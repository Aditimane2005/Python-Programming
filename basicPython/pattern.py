#square pattern
for i in range(1, 5):
    line = ''
    for j in range(1, 5):
        line = line + " *"
    print(line)

#Right triangle
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()

#Inverted right triangle
for i in range(4,0,-1):
        for j in range(i):
             print("*", end=" ")
        print()

# Number triangle
for i in range(1, 6):
         for j in range(1, i + 1):
              print(j, end= " ")
         print()

#Same number triangle
for i in range(1,6):
     for j in range(i):
          print(i, end= " ")
     print()

#Inverted number triangle
for i in range(5,0,-1):
     for j in range(1, i + 1):
          print(j, end=" ")
     print()

#Pyramid star pattern

rows = 5

for i in range(1, rows + 1):
    for j in range(rows - i):
        print(" ", end=" ")

    for k in range(2 * i - 1):
        print("*", end=" ")

    print()

#Diamond pattern

rows = 5

# Upper part
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    print("* " * i)

# Lower part
for i in range(rows - 1, 0, -1):
    print(" " * (rows - i), end="")
    print("* " * i)

#Flyod's Triangle

num = 1

for i in range(1, 6):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

#Alphabet pattern

for i in range(1,6):
     for j in range(i):
          print(chr (65 + j), end=" ")
     print()




