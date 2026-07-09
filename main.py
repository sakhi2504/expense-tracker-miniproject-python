expenselist=[] #list of expenses in form of dictionary

print("Welcome To Expense Tracker📅")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View all Expenses")
    print("3. View Total Spend")
    print("4. Exit")
    Choice=int(input("Please Enter Your Choice: "))

#Add Expense
    if Choice==1:
        date=input("On which Date You spend your money:")
        category=input("Type of expense (for eg: food,shopping,travelling,etc):")
        description=str(input("Write short description about your spend:"))
        amount=float(input("Enter the amount of expense:"))

        expenses={"date":date,
                 "category":category,
                 "description":description,
                 "amount":amount
                 }
        
        expenselist.append(expenses)

        print("\n Expense added sucessfully")

#View all expenses
    elif Choice==2:
        if(len(expenselist)==0):
            print("No expenses added! Go spend first💸")
        else:
            print("Your expenses are listed below:")
            count=1
            for eachexpense in expenselist:
                print(f"Expense Number {count} -> {eachexpense['date']}, {eachexpense['category']},{eachexpense['description']},{eachexpense['amount']}")
                count=count+1


#View Total Spend
    elif Choice==3:
        total=0
        for eachexpense in expenselist:
            total=total+eachexpense["amount"]
            print("Total Spend:",total)

    elif Choice==4:
        print("Thanks for using expense tracker. Save More,Spend less!")

    else:
        print("Please enter Valid Choice")