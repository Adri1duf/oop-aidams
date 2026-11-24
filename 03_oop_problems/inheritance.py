# Problem 1 - vehicles
class Vehicle:
    def drive(self):
        return "Driving a vehicle"


class Car(Vehicle):
    def drive(self):
        return "Driving a car"


class Bicycle(Vehicle):
    def drive(self):
        return "Riding a bicycle"


# Problem 2 - people
class Person:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def introduce(self):
        return f"Hi, I'm {self.name}, {self.age} years old, living in {self.address}."


class Student(Person):
    def __init__(self, name, age, address, field_of_study):
        super().__init__(name, age, address)
        self.field_of_study = field_of_study

    def introduce(self):
        return super().introduce() + f" I study {self.field_of_study}."


class Employee(Person):
    def __init__(self, name, age, address, company):
        super().__init__(name, age, address)
        self.company = company

    def introduce(self):
        return super().introduce() + f" I work at {self.company}."


# Problem 3 - bank accounts
class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

    def transfer(self, destination, amount):
        if not self.withdraw(amount):
            return False
        destination.deposit(amount)
        return True

    def __repr__(self):
        return f"{type(self).__name__}({self.account_number}, balance={self.balance})"


class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance=0, interest_rate=0.03):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return interest

    def check_balance(self):
        return self.balance


if __name__ == "__main__":
    for v in [Vehicle(), Car(), Bicycle()]:
        print(v.drive())

    people = [
        Person("Tom", 40, "Paris"),
        Student("Ana", 20, "Cergy", "Data Science"),
        Employee("Leo", 28, "Lyon", "Airbus"),
    ]
    for p in people:
        print(p.introduce())

    current = BankAccount("FR-001", 100)
    savings = SavingsAccount("FR-002", 1000, interest_rate=0.05)
    print(current.transfer(savings, 30))    # True
    print(current.transfer(savings, 500))   # False, not enough money
    print(current, savings)
    savings.add_interest()
    print(savings.check_balance())          # 1081.5
