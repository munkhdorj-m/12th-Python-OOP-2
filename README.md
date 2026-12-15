# OOP 2 – Encapsulation

Read the OOP lecture (sections 4–5: encapsulation, getters and setters) before you start.
https://drive.google.com/file/d/1Dfu8jYSOsRFwReeNXO6nA0ffTYqtH2BT/view?usp=sharing

- Each exercise is a **separate class**. Write it under its `# Exercise` comment.
- **All attributes must be private**: `self.__Name`, not `self.Name`. The tests check this.
- Write the data type of each attribute as a comment, like Paper 4 asks:
  `self.__Score = 0   # INTEGER`

## Exercise 1

**Problem:**

Write the class `Player`.

    ┌──────────────────────────────────────────────────────────────────┐
    │                             Player                               │
    ├──────────────────────────────────────────────────────────────────┤
    │  Name  : STRING         the player's name                        │
    │  Score : INTEGER        the player's score                       │
    ├──────────────────────────────────────────────────────────────────┤
    │  Constructor()          takes the name as a parameter;           │
    │                         initialises Score to 0                   │
    │  GetName()              returns Name                             │
    │  GetScore()             returns Score                            │
    │  AddPoints()            takes an integer parameter and adds it   │
    │                         to Score                                 │
    └──────────────────────────────────────────────────────────────────┘

Constructor: `__init__(self, pName)`. Method: `AddPoints(self, pPoints)`.

**Example:**

    Input:
      P = Player("Anu")
      P.AddPoints(10)
      P.AddPoints(5)
      print(P.GetName(), P.GetScore())

    Output:
      Anu 15

---

## Exercise 2

**Problem:**

Write the class `Product`. The setters **check** the new value before storing it.

    ┌──────────────────────────────────────────────────────────────────┐
    │                            Product                               │
    ├──────────────────────────────────────────────────────────────────┤
    │  Name  : STRING         the name of the product                  │
    │  Price : REAL           the price                                │
    │  Stock : INTEGER        how many are in the shop                 │
    ├──────────────────────────────────────────────────────────────────┤
    │  Constructor()          initialises all 3 attributes to its      │
    │                         parameter values                         │
    │  GetName()              returns Name                             │
    │  GetPrice()             returns Price                            │
    │  GetStock()             returns Stock                            │
    │  SetPrice()             takes a price as a parameter. If it is   │
    │                         MORE THAN 0, stores it and returns TRUE. │
    │                         Otherwise returns FALSE                  │
    │  SetStock()             takes a stock as a parameter. If it is   │
    │                         0 OR MORE, stores it and returns TRUE.   │
    │                         Otherwise returns FALSE                  │
    └──────────────────────────────────────────────────────────────────┘

Constructor: `__init__(self, pName, pPrice, pStock)`.
Setters: `SetPrice(self, pPrice)`, `SetStock(self, pStock)`.

When a setter returns `FALSE`, the attribute **does not change**.

**Example:**

    Input:
      Pen = Product("Pen", 1.5, 40)
      print(Pen.SetPrice(-3))
      print(Pen.SetPrice(2.25))
      print(Pen.SetStock(0))
      print(Pen.GetPrice(), Pen.GetStock())

    Output:
      False
      True
      True
      2.25 0

---

## Exercise 3

**Problem:**

Write the class `User`. The password must stay **hidden** — there is **no getter** for it.

    ┌──────────────────────────────────────────────────────────────────┐
    │                              User                                │
    ├──────────────────────────────────────────────────────────────────┤
    │  Username : STRING      the user's login name                    │
    │  Password : STRING      the user's password                      │
    ├──────────────────────────────────────────────────────────────────┤
    │  Constructor()          initialises both attributes to its       │
    │                         parameter values                         │
    │  GetUsername()          returns Username                         │
    │  CheckPassword()        takes a password as a parameter.         │
    │                         Returns TRUE if it matches Password,     │
    │                         otherwise FALSE                          │
    │  SetPassword()          takes the old password and a new        │
    │                         password as parameters. Changes Password │
    │                         and returns TRUE only if:                │
    │                           - the old password is correct, and     │
    │                           - the new password has 8 or more       │
    │                             characters.                          │
    │                         Otherwise returns FALSE                  │
    └──────────────────────────────────────────────────────────────────┘

Constructor: `__init__(self, pUsername, pPassword)`.
Methods: `CheckPassword(self, pAttempt)`, `SetPassword(self, pOldPassword, pNewPassword)`.

Do **not** write a `GetPassword()` method. Other code can **check** a password,
but it can never **read** it. This is encapsulation.

**Example:**

    Input:
      U = User("anu07", "secret123")
      print(U.CheckPassword("hello"))
      print(U.SetPassword("secret123", "short"))
      print(U.SetPassword("secret123", "newpass99"))
      print(U.CheckPassword("newpass99"))

    Output:
      False
      False
      True
      True

---

## Exercise 4

**Problem:**

Write the class `Clock`. It stores a time of day.

    ┌──────────────────────────────────────────────────────────────────┐
    │                             Clock                                │
    ├──────────────────────────────────────────────────────────────────┤
    │  Hours   : INTEGER      0 to 23                                  │
    │  Minutes : INTEGER      0 to 59                                  │
    ├──────────────────────────────────────────────────────────────────┤
    │  Constructor()          no parameters; initialises Hours and     │
    │                         Minutes to 0                             │
    │  SetTime()              takes hours and minutes as parameters.   │
    │                         If BOTH are valid, stores them and       │
    │                         returns TRUE. Otherwise changes nothing  │
    │                         and returns FALSE                        │
    │  GetTime()              returns the time as a string "HH:MM",    │
    │                         always with 2 digits each, e.g. "09:05"  │
    │  AddMinute()            adds 1 minute to the time                │
    └──────────────────────────────────────────────────────────────────┘

Constructor: `__init__(self)`. Setter: `SetTime(self, pHours, pMinutes)`.

`AddMinute()` must work like a real clock:

- `09:59` → `10:00`
- `23:59` → `00:00`

*Hint:* if `self.__Hours` is less than 10, put `"0"` in front of it.

**Example:**

    Input:
      C = Clock()
      print(C.GetTime())
      print(C.SetTime(24, 0))
      print(C.SetTime(9, 59))
      C.AddMinute()
      print(C.GetTime())

    Output:
      00:00
      False
      True
      10:00


Each test is worth 1 point. If a test fails, read the **HINT** box under the
error — it usually tells you exactly what is wrong.
