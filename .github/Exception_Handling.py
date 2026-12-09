try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print(a / b)

except ValueError:
    print("Please enter numbers only")

except ZeroDivisionError:
    print("Cannot divide by zero")



class Bank:

    def __init__(self):
        self.balance = 0

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Amount withdrawn successfully!")

    # Check balance
    def check_balance(self):
        print("Your current balance is:", self.balance)


# Create Bank object
bank = Bank()

while True:
    print("\nWelcome to the Bank!")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        bank.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        bank.withdraw(amount)

    elif choice == "3":
        bank.check_balance()

    elif choice == "4":
        print("Thank you for using the Bank. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")