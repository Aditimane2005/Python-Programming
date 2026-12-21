numbers = [10, 40, 20, 50, 30, 50]

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

largest = unique[0]
second = unique[0]

for num in unique:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("Second largest number:", second)