#Q1 (Multiplication Table):
user_input=int(input("enter the number: "))
for number in range(1,11):
    result=number*user_input
    print(result)
print(100*"*")
#Q2 (Count Even Number):
count=0
for number in range(1,31):
    if number %2==0:
        print(number)
        count+=1
print(100*"*")
#Q3 (Password Attempts):
correct_password="python123"
attempts=0
while attempts<3:
    password=input("Enter Password: ")
    if password==correct_password:
        print("Access Granted")
        break
    else:
        print("Wrong Password")
        attempts+=1
if attempts==3:
    print("Access Locked")
print(100*"*")
#Q4 (Calculate Average marks):
marks=int(input("How many marks do you want to enter? "))
total=0
for i in range (marks):
    mark=int(input(f"Enter Mark {i+1}: "))
    total+=mark
avarge=total/marks
print(avarge)
print(100*"*")
#Q5 (Number Gussing Game):
secret_number=7
while True:
    guess=int(input("Guess The Number:)"))
    if guess>secret_number:
        print("Too High")
    elif guess<secret_number:
        print("Too Low")
    else:
        print("CORRECT:)")
        break
print(100*"*")
#Q6 (Simple ATM Menu):
balance=1000
while True:
    print("1.cheak balance")
    print("2.deposit money")
    print("3.withdraw money")
    print("4.EXITS")
    choice=(input("choose an option: "))
    if choice=="1":
        print("the current balance")
    elif choice=="2":
        amount=int(input("Enter amount: "))
        balance+=amount
    elif choice=="3":
        amount=int(input("Enter amount: "))
        if amount>balance:
            print("Insufficient balance")
        else:
            balance-=amount
    elif choice=="4":
        print("Thank You:)")
        break
    else:
        print("invalid option")
print(50*"*")

        
    