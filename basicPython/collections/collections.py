students = ["Rahul" , "Meena", " Sanket"]

print(type(students))
print(students)

students.append("Kavya") #append at least
print(students)

students.insert(1, "Riya") # insert at index number
print(students)

students.pop() # last element
print(students)

students.remove("Riya")#element
print(students)

students.clear()
print(students)

#numArray = [1,2,3,4,5,6,7,8,9,10]
numArray = list(range(1,11))
print(numArray)
print(max(numArray))
print(len(numArray))
print(min(numArray))
