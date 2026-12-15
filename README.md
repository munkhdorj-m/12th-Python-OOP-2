# OOP 1 – Constructors and Methods

Read the OOP lecture (sections 1–3: classes, objects, the constructor, methods) before you start.
https://drive.google.com/file/d/1Dfu8jYSOsRFwReeNXO6nA0ffTYqtH2BT/view?usp=sharing

**Rules for this assignment**

- Each exercise is a **separate class**. Write it under its `# Exercise` comment.
- Store every attribute with `self`, e.g. `self.Name = pName`
- In this first set, attributes are **public** (`self.Name`). We will make them
  private later, when we learn encapsulation.
- Every method has `self` as its **first** parameter.
- Methods **return** their answer — do not print.

## Exercise 1

**Problem:**

Write the **constructor** for the class `Pet`.

`__init__(self, pName, pAnimal, pAge)`

Store the three parameters in these attributes:

| Attribute | Data type | Example |
|---|---|---|
| `Name` | STRING | `"Rex"` |
| `Animal` | STRING | `"dog"` |
| `Age` | INTEGER | `3` |

**Example:**

    Input:
      MyPet = Pet("Rex", "dog", 3)
      print(MyPet.Name)
      print(MyPet.Age)

    Output:
      Rex
      3

---

## Exercise 2

**Problem:**

Write the class `Rectangle`.

`__init__(self, pWidth, pHeight)`

- Store the parameters in the attributes `Width` and `Height`

`Area()`

- Return the area: width × height

`Perimeter()`

- Return the perimeter: 2 × (width + height)

**Example:**

    Input:
      R = Rectangle(4, 3)
      print(R.Area())
      print(R.Perimeter())

    Output:
      12
      14

---

## Exercise 3

**Problem:**

Write the class `Counter`. Its methods **change** the attribute — they do not return anything.

`__init__(self)`

- No parameters (only `self`). Set the attribute `Count` to `0`

`Increase()`

- Add 1 to `Count`

`Decrease()`

- Take 1 away from `Count` — but `Count` must never go below `0`

`Reset()`

- Set `Count` back to `0`

**Example:**

    Input:
      Clicks = Counter()
      Clicks.Increase()
      Clicks.Increase()
      Clicks.Increase()
      Clicks.Decrease()
      print(Clicks.Count)
      Clicks.Reset()
      Clicks.Decrease()
      print(Clicks.Count)

    Output:
      2
      0

*Hint:* inside a method, always use `self.Count`. Writing just `Count = Count + 1`
makes a new local variable, and the object does not change.

---

## Exercise 4

**Problem:**

Write the class `Student`.

`__init__(self, pName, pScore)`

- Store the parameters in the attributes `Name` and `Score`

`HasPassed()`

- Return `True` if `Score` is 50 or more, otherwise `False`

`Grade()`

- Return the grade for `Score`:

| Score | Grade |
|---|---|
| 80 – 100 | `"A"` |
| 60 – 79 | `"B"` |
| 40 – 59 | `"C"` |
| 0 – 39 | `"U"` |

`Report()`

- Return a string in the format: `<Name> scored <Score> (<Grade>)`
- A method can call another method of the same object: `self.Grade()`

**Example:**

    Input:
      S = Student("Anu", 85)
      print(S.HasPassed())
      print(S.Grade())
      print(S.Report())

    Output:
      True
      A
      Anu scored 85 (A)

---

## Exercise 5

**Problem:**

Write the class `BankAccount`.

`__init__(self, pOwner)`

- Store the parameter in the attribute `Owner`
- Set the attribute `Balance` to `0` — every new account starts empty

`Deposit(pAmount)`

- If `pAmount` is more than 0: add it to `Balance` and return `True`
- Otherwise: change nothing and return `False`

`Withdraw(pAmount)`

- If `pAmount` is more than 0 **and** there is enough money in `Balance`:
  take it away from `Balance` and return `True`
- Otherwise: change nothing and return `False`

**Example:**

    Input:
      Account = BankAccount("Anu")
      print(Account.Deposit(100))
      print(Account.Withdraw(30))
      print(Account.Withdraw(500))
      print(Account.Balance)

    Output:
      True
      True
      False
      70

---
