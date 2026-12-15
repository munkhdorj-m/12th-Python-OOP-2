import pytest

import assignment


def test1_pet_attributes():
    p = assignment.Pet("Rex", "dog", 3)
    assert p.Name == "Rex"
    assert p.Animal == "dog"
    assert p.Age == 3


def test1_two_pets():
    first = assignment.Pet("Rex", "dog", 3)
    second = assignment.Pet("Tom", "cat", 5)
    assert first.Name == "Rex"
    assert second.Name == "Tom"
    assert first.Age == 3
    assert second.Age == 5


def test2_rectangle_attributes():
    r = assignment.Rectangle(4, 3)
    assert r.Width == 4
    assert r.Height == 3


def test2_area():
    assert assignment.Rectangle(4, 3).Area() == 12
    assert assignment.Rectangle(10, 1).Area() == 10
    assert assignment.Rectangle(5, 5).Area() == 25


def test2_perimeter():
    assert assignment.Rectangle(4, 3).Perimeter() == 14
    assert assignment.Rectangle(10, 1).Perimeter() == 22
    assert assignment.Rectangle(5, 5).Perimeter() == 20


def test3_counter_starts_at_zero():
    c = assignment.Counter()
    assert c.Count == 0


def test3_increase():
    c = assignment.Counter()
    c.Increase()
    c.Increase()
    c.Increase()
    assert c.Count == 3


def test3_decrease_and_reset():
    c = assignment.Counter()
    c.Increase()
    c.Increase()
    c.Decrease()
    assert c.Count == 1
    c.Decrease()
    c.Decrease()
    assert c.Count == 0
    c.Increase()
    c.Increase()
    c.Reset()
    assert c.Count == 0


def test3_counters_are_separate():
    first = assignment.Counter()
    second = assignment.Counter()
    first.Increase()
    first.Increase()
    second.Increase()
    assert first.Count == 2
    assert second.Count == 1


def test4_student_attributes():
    s = assignment.Student("Anu", 85)
    assert s.Name == "Anu"
    assert s.Score == 85


def test4_has_passed():
    assert assignment.Student("Anu", 85).HasPassed() == True
    assert assignment.Student("Bat", 50).HasPassed() == True
    assert assignment.Student("Tom", 49).HasPassed() == False


@pytest.mark.parametrize("score, grade", [
    [100, "A"],
    [80, "A"],
    [79, "B"],
    [60, "B"],
    [59, "C"],
    [40, "C"],
    [39, "U"],
    [0, "U"],
])
def test4_grade(score, grade):
    assert assignment.Student("Anu", score).Grade() == grade


def test4_report():
    assert assignment.Student("Anu", 85).Report() == "Anu scored 85 (A)"
    assert assignment.Student("Bat", 42).Report() == "Bat scored 42 (C)"


def test5_new_account():
    a = assignment.BankAccount("Anu")
    assert a.Owner == "Anu"
    assert a.Balance == 0


def test5_deposit():
    a = assignment.BankAccount("Anu")
    assert a.Deposit(100) == True
    assert a.Deposit(50) == True
    assert a.Balance == 150
    assert a.Deposit(0) == False
    assert a.Deposit(-20) == False
    assert a.Balance == 150


def test5_withdraw():
    a = assignment.BankAccount("Anu")
    a.Deposit(100)
    assert a.Withdraw(30) == True
    assert a.Balance == 70
    assert a.Withdraw(70) == True
    assert a.Balance == 0
    assert a.Withdraw(1) == False
    assert a.Withdraw(-5) == False
    assert a.Balance == 0


def test5_accounts_are_separate():
    first = assignment.BankAccount("Anu")
    second = assignment.BankAccount("Bat")
    first.Deposit(100)
    second.Deposit(20)
    first.Withdraw(10)
    assert first.Balance == 90
    assert second.Balance == 20
