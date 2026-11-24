from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
import itertools


_ids = itertools.count(1)


class ProblemStatus(Enum):
    PENDING = "pending"
    IN_REVIEW = "in review"
    RESOLVED = "resolved"


class User(ABC):
    def __init__(self, name, password):
        self.id = next(_ids)
        self.name = name
        self._password = password
        self.logged_in = False

    def login(self, password):
        self.logged_in = password == self._password
        return self.logged_in

    def logout(self):
        self.logged_in = False

    def __repr__(self):
        return f"{type(self).__name__}({self.name})"


class Patient(User):
    def __init__(self, name, password):
        super().__init__(name, password)
        self.problems = []

    def submit_problem(self, description):
        problem = HealthProblem(self, description)
        self.problems.append(problem)
        return problem

    def history(self):
        return [p.prescription for p in self.problems if p.prescription]


class Doctor(User):
    def __init__(self, name, password, specialty):
        super().__init__(name, password)
        self.specialty = specialty
        self.balance = 0

    def write_prescription(self, problem, text, previous=None):
        problem.prescription = Prescription(self, text, previous)
        problem.set_status(ProblemStatus.RESOLVED)
        return problem.prescription


class Organizer(User):
    def __init__(self, name, password):
        super().__init__(name, password)
        self.members = []

    def register_member(self, name, role, **extra):
        cls = {"patient": Patient, "doctor": Doctor}[role]
        member = cls(name, "temp1234", **extra)
        self.members.append(member)
        return member

    def assign_doctor(self, problem, doctor):
        problem.set_status(ProblemStatus.IN_REVIEW)
        problem.doctor = doctor

    def send_prescription(self, problem):
        if problem.prescription is None:
            raise ValueError("no prescription yet")
        return problem.prescription

    def forward_payment(self, payment, doctor):
        if not payment.done:
            raise ValueError("payment not processed")
        doctor.balance += payment.amount


class HealthProblem:
    def __init__(self, patient, description):
        self.patient = patient
        self.description = description
        self.status = ProblemStatus.PENDING
        self.created_at = datetime.now()
        self.updated_at = self.created_at
        self.doctor = None
        self.prescription = None

    def set_status(self, status):
        self.status = status
        self.updated_at = datetime.now()


class Prescription:
    def __init__(self, doctor, content, previous=None):
        self.doctor = doctor
        self.content = content
        self.previous = previous
        self.issued_at = datetime.now()


class Payment(ABC):
    def __init__(self, amount):
        self.amount = amount
        self.done = False
        self.paid_at = None

    def process(self):
        self.done = self._execute()
        if self.done:
            self.paid_at = datetime.now()
        return self.done

    @abstractmethod
    def _execute(self):
        ...


class Cash(Payment):
    def _execute(self):
        return True


class Check(Payment):
    def __init__(self, amount, check_number, bank):
        super().__init__(amount)
        self.check_number = check_number
        self.bank = bank

    def _execute(self):
        return bool(self.check_number)


class CreditCard(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.last4 = card_number[-4:]   # never keep the full number

    def _execute(self):
        return len(self.last4) == 4


if __name__ == "__main__":
    org = Organizer("Admin", "admin")
    alice = org.register_member("Alice", "patient")
    house = org.register_member("Dr House", "doctor", specialty="diagnostics")

    pb = alice.submit_problem("headache for 3 days")
    org.assign_doctor(pb, house)
    house.write_prescription(pb, "paracetamol, rest, come back in 1 week")
    print(org.send_prescription(pb).content, "|", pb.status.value)

    payment = CreditCard(30, "4970101234567890")
    if payment.process():
        org.forward_payment(payment, house)
    print(house, "balance:", house.balance, "| card stored as", payment.last4)
