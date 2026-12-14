balance=10000
withdraw = 3000
if withdraw > 0:
    if withdraw <=balance:
       balance = balance - withdraw
       print("Wthdrawal successful")
       print("Remaining Balance: " , balance)
    else:
        print("Insfficient balance") 
else:
    print("Invalid amount")
