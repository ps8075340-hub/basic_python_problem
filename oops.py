# Program to find Area and Perimeter of rectangle.

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def display(self):
        area = self.length * self.breadth
        perimeter = 2 * (self.length + self.breadth)

        print("Area:", area)
        print("Perimeter:", perimeter)


length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))

s1 = Rectangle(length, breadth)
s1.display()







#Program on bank account.

class BankAccount:
    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Current balance:", self.balance)

    def withdrawn(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Current balance:", self.balance)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account holder:", self.holder_name)
        print("Balance:", self.balance)


holder_name = input("Enter holder name: ")
balance = int(input("Enter initial balance: "))

w1 = BankAccount(holder_name, balance)

deposit = int(input("Enter deposit amount: "))
w1.deposit(deposit)

withdrawn = int(input("Enter withdrawal amount: "))
w1.withdrawn(withdrawn)

w1.display()
