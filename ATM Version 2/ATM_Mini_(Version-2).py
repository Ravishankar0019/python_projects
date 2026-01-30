# ATM Mini Project (Version - 2)
balance = 5000
daliy_limit = 3000
corrent_pin = 1234
attemp = 0

# ----------- PIN Verification -----------
while attemp < 3:
    pin = int(input("Enter ATM PIN : "))

    if pin == corrent_pin:
        print("PIN Verified Successfully")
        break
    else:
        print("Wrong PIN")
        attemp += 1
if attemp == 3:
    print("Account Blocked")
else:
    # --------- ATM MENU -----------
    while True:
        print("\n----ATM MENU ----")
        print("1. Balance Check")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Exit")

        choice = int(input("Enter your choice : "))

        if choice == 1:
            print("Your Balance : ",balance)

        elif choice == 2:
            amount = int(input("Enter Withdraw Amount : "))
            if amount > balance:
                print("Insufficient Balance")
            elif amount > daliy_limit:
                print("Daliy Limit Exceeded")
            else:
                balance -= amount
                daliy_limit -= amount
                print("Please Collect Your Cash")
                print("----- ATM RECEIPT -----")
                print("Withdraw Amount : ",amount)
                print("Remaining Balance : ",balance)
                print("Thank You")
        
        elif choice == 3:
            amount = int(input("Enter Deposit Amount : "))
            balance += amount
            print("Amount Deposit Successfully")
            print("----- ATM RECEIPT -----")
            print("Deposit Amount : ",amount)
            print("Updated Balance : ",balance)
            print("Thank You")
        
        elif choice == 4:
            print("Thank you for using ATM")
            break
        else:
            print("Invalid Choice")