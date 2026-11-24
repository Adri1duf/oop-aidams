# UML - ABCD Records

Mail-order company selling CDs and tapes to record club members. Diagrams in Mermaid (rendered by GitHub). Use case diagrams are drawn as flowcharts: ellipses = use cases, boxes = actors, the frame = system boundary.

## Level 1

### 1.1 Use case diagram

```mermaid
flowchart LR
  M[Actor: Member]
  C[Actor: Order Processing Clerk]
  subgraph SYS [ABCD Records - order system]
    UC1([Place Order])
    UC2([Verify Membership])
    UC3([Process Order])
    UC4([Make Payment])
  end
  M --- UC1
  M --- UC4
  C --- UC2
  C --- UC3
```

### 1.2 Class diagram

```mermaid
classDiagram
  class Member {
    -member_id: int
    -name: str
    -address: str
    -email: str
    +place_order(items: list) Order
    +pay(order: Order)
  }
  class Order {
    -order_id: int
    -date: date
    -status: str
    -total: float
    +add_item(item, qty: int)
    +compute_total() float
  }
  class OrderProcessingClerk {
    -employee_id: int
    -name: str
    +verify_membership(m: Member) bool
    +process_order(o: Order)
  }
  Member "1" --> "0..*" Order : places
  OrderProcessingClerk "1" --> "0..*" Order : processes
  OrderProcessingClerk ..> Member : verifies
```

## Level 2

### 2.1 Complete use case diagram

```mermaid
flowchart LR
  M[Actor: Member]
  RM[Actor: Royal Member]
  NM[Actor: Non-Member]
  OPC[Actor: Order Processing Clerk]
  CDC[Actor: Collection Department Clerk]
  subgraph SYS [ABCD Records - order system]
    PO([Place Order])
    VM([Verify Membership])
    VA([Verify Item Availability])
    AD([Apply Discount])
    OU([Order Unavailable Items])
    PR([Process Order])
    PI([Print Invoice])
    PS([Print Shipping List])
    MP([Make Payment])
    SA([Send Membership Application])
  end
  RM -->|is a| M
  M --- PO
  M --- MP
  NM --- PO
  OPC --- PR
  CDC --- MP
  PO -. «include» .-> VM
  PO -. «include» .-> VA
  SA -. «extend» .-> VM
  AD -. «extend» .-> PO
  OU -. «extend» .-> PO
  PR -. «include» .-> PI
  PR -. «include» .-> PS
```

How to read it:
- **include** (always happens): placing an order always verifies membership and item availability; processing an order always prints the invoice and the shipping list.
- **extend** (only sometimes): the membership application is sent only when verification fails (non-member); the discount and ordering unavailable items only apply to Royal members.
- Royal Member is a specialisation of Member (actor generalisation), so it inherits all Member use cases.
- The Collection Department Clerk handles payments; the Order Processing Clerk handles verification and processing. Every order is also written to the daily records file (internal, not a separate actor).

### 2.2 Complete class diagram

```mermaid
classDiagram
  class Member {
    <<abstract>>
    -member_id: int
    -name: str
    -address: str
    +place_order() Order
    +discount_rate() float*
    +can_order_unavailable() bool*
  }
  class RoyalMember {
    -priority_level: int
    +discount_rate() float
    +can_order_unavailable() bool
  }
  class RegularMember {
    +discount_rate() float
    +can_order_unavailable() bool
  }
  class NonMember {
    -name: str
    -address: str
    +request_application() MembershipApplication
  }
  class MembershipApplication {
    -sent_date: date
    -status: str
  }
  class Order {
    -order_id: int
    -date: date
    -status: OrderStatus
    +add_line(item: Item, qty: int)
    +total() float
  }
  class OrderLine {
    -quantity: int
    -backordered: bool
    +subtotal() float
  }
  class Item {
    <<abstract>>
    -code: str
    -title: str
    -artist: str
    -price: float
    -stock: int
    +is_available() bool
  }
  class CD
  class Tape
  class Invoice {
    -invoice_id: int
    -amount: float
    +print()
  }
  class ShippingList {
    -address: str
    +print()
  }
  class Payment {
    <<abstract>>
    -amount: float
    -date: date
    +process() bool*
  }
  class Cash
  class Check {
    -check_number: str
  }
  class BankDraft {
    -draft_number: str
    -bank: str
  }
  class OrderProcessingClerk {
    +verify_membership(m: Member) bool
    +process_order(o: Order)
  }
  class CollectionDepartmentClerk {
    +collect(p: Payment) bool
  }
  class DailyRecordsFile {
    -date: date
    +save(o: Order)
  }
  Member <|-- RoyalMember
  Member <|-- RegularMember
  Item <|-- CD
  Item <|-- Tape
  Payment <|-- Cash
  Payment <|-- Check
  Payment <|-- BankDraft
  Member "1" --> "0..*" Order : places
  Order "1" *-- "1..*" OrderLine
  OrderLine "0..*" --> "1" Item
  Order "1" *-- "1" Invoice
  Order "1" *-- "1" ShippingList
  Order "1" --> "0..1" Payment : paid by
  NonMember "1" --> "0..1" MembershipApplication : receives
  OrderProcessingClerk "1" --> "0..*" Order : processes
  CollectionDepartmentClerk "1" --> "0..*" Payment : collects
  DailyRecordsFile "1" o-- "0..*" Order : records
```

Choices:
- **Member types**: abstract `Member` with `RoyalMember` / `RegularMember`. The difference is behaviour (discount, priority, can order unavailable items), so polymorphism instead of `if member.type == "royal"`.
- **Item types**: `CD` and `Tape` inherit from `Item`.
- **Payment types**: `Cash`, `Check`, `BankDraft` inherit from `Payment` and each implements `process()`.
- **Compositions**: order lines, invoice and shipping list only exist for their order.
- **Aggregation**: the daily records file references orders but does not own them.
- Non-members are not `Member` subclasses: they cannot order, they only receive an application.

### Scenario: a Royal member orders 2 CDs (one unavailable) and pays by check

Objects at the end of the scenario:

```mermaid
classDiagram
  class alice_RoyalMember {
    member_id = 42
    name = "Alice"
  }
  class order_1001_Order {
    status = PROCESSED
  }
  class line1_OrderLine {
    quantity = 1
    backordered = false
  }
  class line2_OrderLine {
    quantity = 1
    backordered = true
  }
  class cdA_CD {
    title = "Kind of Blue"
    stock = 4
  }
  class cdB_CD {
    title = "Blue Train"
    stock = 0
  }
  class pay_Check {
    check_number = "0012345"
    amount = 27.0
  }
  alice_RoyalMember --> order_1001_Order
  order_1001_Order *-- line1_OrderLine
  order_1001_Order *-- line2_OrderLine
  line1_OrderLine --> cdA_CD
  line2_OrderLine --> cdB_CD
  order_1001_Order --> pay_Check
```

Because Alice is a Royal member, the unavailable CD is accepted as a back-order (`backordered = true`) and her discount is applied to the total.

## Level 3 - Sequence diagrams

### 3.1 Complete order processing

```mermaid
sequenceDiagram
  actor M as Member
  participant OPC as OrderProcessingClerk
  participant O as Order
  participant I as Item
  participant F as DailyRecordsFile
  M->>OPC: place_order(items)
  OPC->>OPC: verify_membership(member)
  OPC->>O: create Order
  loop for each requested item
    OPC->>I: is_available()
    I-->>OPC: yes / no
    alt available
      OPC->>O: add_line(item, qty)
    else unavailable and Royal member
      OPC->>O: add_line(item, qty, backordered)
    else unavailable and Regular member
      OPC-->>M: item refused
    end
  end
  OPC->>O: total() with discount_rate()
  OPC->>O: print invoice and shipping list
  OPC->>F: save(order)
  OPC-->>M: invoice
```

### 3.2 Membership verification (success and failure)

```mermaid
sequenceDiagram
  actor C as Customer
  participant OPC as OrderProcessingClerk
  participant DB as MemberRecords
  C->>OPC: place_order(member_id)
  OPC->>DB: find(member_id)
  alt member found
    DB-->>OPC: member
    OPC-->>C: order accepted, continue
  else not found
    DB-->>OPC: none
    OPC->>OPC: create MembershipApplication
    OPC-->>C: send membership application form
  end
```

### 3.3 Payment processing (all payment types)

```mermaid
sequenceDiagram
  actor M as Member
  participant CDC as CollectionDepartmentClerk
  participant P as Payment
  participant O as Order
  M->>CDC: pay(order, method)
  alt cash
    CDC->>P: Cash(amount).process()
  else check
    CDC->>P: Check(amount, number).process()
  else bank draft
    CDC->>P: BankDraft(amount, number, bank).process()
  end
  P-->>CDC: True / False
  alt accepted
    CDC->>O: status = PAID
    CDC-->>M: receipt
  else refused
    CDC-->>M: payment refused, order on hold
  end
```

### 3.4 Item reordering for Royal members

```mermaid
sequenceDiagram
  actor RM as RoyalMember
  participant OPC as OrderProcessingClerk
  participant I as Item
  participant S as Supplier
  RM->>OPC: place_order(unavailable item)
  OPC->>I: is_available()
  I-->>OPC: False
  OPC->>RM: can_order_unavailable()
  RM-->>OPC: True
  OPC->>S: reorder(item, qty)
  S-->>OPC: expected delivery date
  OPC-->>RM: back-order confirmed with date
  S->>I: restock(qty)
  I-->>OPC: item available
  OPC-->>RM: item shipped
```
