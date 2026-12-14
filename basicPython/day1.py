age = 10
if age > 18:
    print("Adult")
else:
    print("Minor")


#0-34 FAIL
#35 - 60 PASS second class
#60 - 74 PASS with first class
#75 - 100 Pass with Disti

marks = -100

if marks >= 0 and marks <= 100:
    if marks < 35:
        print("FAIL")
    elif marks < 60:
        print("Pass with Second Class")
    elif marks < 75:
        print("Pass with First Class")
    else:
        print("Pass with Distinction")
else:
    print("Invalid Marks")

for i in range(1,6):
    print(i)

for i in range(1, 11):
    if i ==5:
       # break
       #continue
       pass
    print("9 * ",  i ," = " , 9 * i)


    
    