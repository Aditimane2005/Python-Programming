name = "Aditi"
age = 21
salary = 40000
percentage = 85.4
is_student = True
print(name)
print(age)
print(salary)
print(percentage)
print(is_student)

print(type(name))
print(type(age))
print(type(is_student))
#str, int, float, bool, list, tuple
print(type(percentage))
first_name = "Rahul"
last_name = "Patil"
print(first_name + " " + last_name) 
print(first_name * 3)
print (len(first_name)) #returns length of string
print(first_name.upper())
print(first_name.lower())

#boolean
is_login = True
is_admin = False
print(type(is_login))

#List
fruits = ["Apple", "Banana", "Orange"]
print(fruits[2])
fruits.append("Mango")
print(fruits)
print(type(fruits))

#Tuple
colors = ("Red", "Green", "Blue")
print(colors[0])
print(colors)

#Range
num1 = range(1,6)
print(list(num1))

#Set
num2 = {10, 20, 30 , 20, 30}
print(num2)
print(type(num2))

#Dictionary
student = {
    "name":"Rahul",
    "age":21,
    "course":"Python"
}
print(student)
print(type(student))
print(student["course"])

#None
result=None
print(result)
print(type(result))

#Memory Location
a=10
b=a
print(a)
print(b)
print(id(a))
print(id(b))

#Demostration
a=10
b=a
a= 50
print(a)
print(b)

#Demostration mutable objects
list1={10,20,30}
list2 = list1
#list1.append(40)
print(list1)
print(list2)

#Demostration immnutable ojects
x=10
y=x
x=x + 5
print(x)
print(y)

import sys
x = [10,20,30]
print(sys.getsizeof(x))  # 88 byte

#membership
print("Apple" in fruits)
print("apple" not in fruits)

#indetify operators
a= [10,20]
b=a
c = [10,20]
print( a is b)
print(a is c)
print(a == c)