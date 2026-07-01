class Wallet:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def check_balance(self):
        print(f"{self.name}'s Balance: ₹{self.balance}")

    def add_cash(self, amount):
        self.balance += amount
        print(f"₹{amount} added to {self.name}'s wallet.")

    def send_money(self, other, amount):
        if amount <= self.balance:
            self.balance -= amount
            other.balance += amount
            print(f"₹{amount} sent from {self.name} to {other.name}.")
        else:
            print("Insufficient balance!")

u1 = Wallet("Rahul", 1000)
u2 = Wallet("Bhiku", 500)

u1.check_balance()
u2.check_balance()

u1.add_cash(200)
u1.send_money(u2, 300)

u1.check_balance()
u2.check_balance() 

