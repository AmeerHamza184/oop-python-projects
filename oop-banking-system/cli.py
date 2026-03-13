from src.bank import Bank, SavingsAccount, CurrentAccount

bank = Bank()

while True:

    print("\n1 Open Savings")
    print("2 Open Current")
    print("3 Deposit")
    print("4 Withdraw")
    print("5 Transfer")
    print("6 Exit")

    choice = input("Choose option: ")

    try:

        if choice == "1":

            acc = input("Account ID: ")
            name = input("Owner name: ")

            bank.open_account(SavingsAccount(acc, name))

        elif choice == "2":

            acc = input("Account ID: ")
            name = input("Owner name: ")

            bank.open_account(CurrentAccount(acc, name))

        elif choice == "3":

            acc = input("Account ID: ")
            amount = float(input("Amount: "))

            bank.get_account(acc).deposit(amount)

        elif choice == "4":

            acc = input("Account ID: ")
            amount = float(input("Amount: "))

            bank.get_account(acc).withdraw(amount)

        elif choice == "5":

            a = input("From account: ")
            b = input("To account: ")
            amount = float(input("Amount: "))

            bank.transfer(a, b, amount)

        elif choice == "6":
            break

    except Exception as e:
        print("Error:", e)