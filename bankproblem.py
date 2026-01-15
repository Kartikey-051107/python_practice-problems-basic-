
balance=1000

while True:
    
    print("choose your desired task:")
    print("1.To check bank balance ")
    print("2.To withdraw money")
    print("3.To deposit money4" \
    "")
    print("4.To quit")
    choice=int(input())
    
    if choice==1:
        print("---------------")
        print(balance)
        print("---------------")
    if choice==2:
        amount=int(input("enter the amount to be withdrawn:"))
        if amount>balance:
            print(f"your balace is {balance} sp you can witdraw {balance} aat max ")
            print("---------------")
        if amount<=balance:
            balance-=amount
            print(f"{amount} has been withdrawn and now remaining balance is {balance}")
            print("---------------")
    if choice==3:
        money=int(input("enter the amount to be deposited:"))
        balance+=money
        print(f"{money} is successfully deposited and now your bank balance is {balance}")
        print("---------------")
    if choice==4:
        break 
