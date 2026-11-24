# UML - Hospital Management System

Diagrams are written in Mermaid so GitHub renders them directly. Implementation: [`hospital.py`](hospital.py).

## Task 1 - Basic class diagram

```mermaid
classDiagram
  class Patient {
    -id: int
    -name: str
    -password: str
    -email: str
    +submit_problem(description: str) HealthProblem
    +pay(amount: float, method: Payment)
    +view_prescriptions() list
  }
  class Doctor {
    -id: int
    -name: str
    -password: str
    -specialty: str
    +consult(problem: HealthProblem)
    +write_prescription(problem: HealthProblem) Prescription
  }
  class Organizer {
    -id: int
    -name: str
    -password: str
    +review_problem(problem: HealthProblem)
    +assign_doctor(problem: HealthProblem, doctor: Doctor)
    +send_prescription(patient: Patient, p: Prescription)
  }
  Organizer "1" --> "0..*" Patient : manages
  Organizer "1" --> "1..*" Doctor : arranges consultations with
  Patient "0..*" --> "0..*" Doctor : consults
```

- The organizer is the hub: patients and doctors never talk directly to arrange things, they go through the organizer.
- A patient can see several doctors over time and a doctor sees many patients, so `0..*` on both sides.

## Task 2 - Full class diagram (6 classes)

```mermaid
classDiagram
  class Patient {
    -id: int
    -name: str
    -password: str
    +submit_problem(description: str) HealthProblem
    +pay(payment: Payment) bool
  }
  class Doctor {
    -id: int
    -name: str
    -specialty: str
    +write_prescription(problem: HealthProblem, text: str) Prescription
  }
  class Organizer {
    -id: int
    -name: str
    +assign_doctor(problem: HealthProblem, doctor: Doctor)
    +send_prescription(problem: HealthProblem)
    +forward_payment(payment: Payment, doctor: Doctor)
  }
  class HealthProblem {
    -id: int
    -description: str
    -submitted_at: datetime
  }
  class Prescription {
    -id: int
    -content: str
    -issued_at: datetime
  }
  class Payment {
    <<abstract>>
    -amount: float
    -paid_at: datetime
    +process() bool*
  }
  class Check {
    -check_number: str
    -bank: str
    +process() bool
  }
  class Cash {
    +process() bool
  }
  class CreditCard {
    -last4: str
    -expiry: str
    +process() bool
  }
  Patient "1" *-- "0..*" HealthProblem : submits
  HealthProblem "1" *-- "0..1" Prescription : answered by
  HealthProblem "0..*" --> "0..1" Doctor : assigned to
  Doctor "1" --> "0..*" Prescription : writes
  Organizer "1" --> "0..*" HealthProblem : reviews
  Prescription "1" --> "0..1" Payment : paid by
  Payment <|-- Check
  Payment <|-- Cash
  Payment <|-- CreditCard
```

Choices:
- **Composition** Patient → HealthProblem: a problem has no meaning without the patient who posted it.
- **Composition** HealthProblem → Prescription: the prescription answers one specific problem.
- **Inheritance** for payment types: each type stores different data (check number, card digits) and processes differently, so a class per type is better than an enum here.

## Task 2 - Sequence: submit a problem, get a prescription, pay

```mermaid
sequenceDiagram
  actor P as Patient
  participant O as Organizer
  participant D as Doctor
  participant HP as HealthProblem
  P->>HP: submit_problem(description)
  HP-->>O: new problem (status = PENDING)
  O->>HP: review()
  O->>D: assign_doctor(problem)
  D->>HP: write_prescription(text)
  HP-->>O: prescription ready
  O->>P: send_prescription(prescription)
  P->>O: pay(payment)
  O->>O: payment.process()
  O->>D: forward_payment(amount)
```

## Task 3 - Advanced class diagram

```mermaid
classDiagram
  class User {
    <<abstract>>
    -id: int
    -name: str
    -password: str
    +login(password: str) bool
    +logout()
  }
  class Patient {
    +submit_problem(description: str) HealthProblem
    +history() list
  }
  class Doctor {
    -specialty: str
    +write_prescription(problem: HealthProblem, text: str) Prescription
  }
  class Organizer {
    +register_member(name: str, role: str) User
    +assign_doctor(problem: HealthProblem, doctor: Doctor)
    +send_prescription(problem: HealthProblem)
    +forward_payment(payment: Payment, doctor: Doctor)
  }
  class HealthProblem {
    -description: str
    -status: ProblemStatus
    -created_at: datetime
    -updated_at: datetime
    +set_status(s: ProblemStatus)
  }
  class ProblemStatus {
    <<enumeration>>
    PENDING
    IN_REVIEW
    RESOLVED
  }
  class Prescription {
    -content: str
    -issued_at: datetime
  }
  class Payment {
    <<abstract>>
    -amount: float
    -paid_at: datetime
    +process() bool*
  }
  User <|-- Patient
  User <|-- Doctor
  User <|-- Organizer
  Patient "1" *-- "0..*" HealthProblem
  HealthProblem --> ProblemStatus
  HealthProblem "1" *-- "0..1" Prescription
  HealthProblem "0..*" --> "0..1" Doctor : assigned to
  Prescription "0..*" --> "0..1" Prescription : previous
  Prescription "1" --> "0..1" Payment
  Payment <|-- Check
  Payment <|-- Cash
  Payment <|-- CreditCard
```

- `User` holds the shared attributes (id, name, password) and login/logout.
- Payment uses polymorphism: the organizer calls `payment.process()` without knowing the concrete type (Strategy-like). Adding PayPal later = one new subclass.
- `ProblemStatus` enum tracks pending / in review / resolved, with timestamps on the problem.
- `previous` link lets a prescription reference an older one (follow-up).

### System sequence 1 - Patient registration

```mermaid
sequenceDiagram
  actor P as Patient
  actor O as Organizer
  participant S as System
  P->>O: asks to join (name, email)
  O->>S: register_member(name, "patient")
  S->>S: generate id + temporary password
  S-->>O: member id, password
  O-->>P: send credentials
  P->>S: login(id, password)
  S-->>P: welcome page
```

### System sequence 2 - Consultation flow

```mermaid
sequenceDiagram
  actor P as Patient
  actor O as Organizer
  actor D as Doctor
  participant S as System
  P->>S: submit_problem(description)
  S-->>O: notify new problem (PENDING)
  O->>S: set_status(IN_REVIEW)
  O->>S: assign_doctor(problem, doctor)
  S-->>D: notify assignment
  D->>S: write_prescription(problem, text)
  S->>S: set_status(RESOLVED)
  O->>S: send_prescription(problem)
  S-->>P: prescription available
```

### System sequence 3 - Payment processing

```mermaid
sequenceDiagram
  actor P as Patient
  participant S as System
  participant Pay as Payment
  actor O as Organizer
  actor D as Doctor
  P->>S: pay(amount, method)
  S->>Pay: process()
  alt payment accepted
    Pay-->>S: True
    S-->>P: receipt
    S-->>O: payment received
    O->>D: forward_payment(amount)
  else refused
    Pay-->>S: False
    S-->>P: error, try another method
  end
```

## Questions

1. **Patient consulting several doctors**: the link is between `HealthProblem` and `Doctor`, not directly patient–doctor. Each problem gets its own doctor, so one patient with three problems can see three doctors. If one problem needs several doctors, change the multiplicity to `0..*` and add a `Consultation` class (problem, doctor, date, notes).
2. **Reusable prescriptions**: keep each prescription tied to one problem (traceability), but allow a `previous` reference so a doctor can renew an old one instead of copying it.
3. **Pattern for payment**: Strategy (or plain polymorphism): `Payment` is the interface, `Check` / `Cash` / `CreditCard` implement `process()`. New payment method = new class, nothing else changes (Open/Closed).
4. **Data integrity for payments**: amount is set by the system, not typed by the patient; status changes only after `process()` returns True; payment and status update saved in the same database transaction; never store full card numbers (last 4 digits only); keep a log of every forwarded payment.
