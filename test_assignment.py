import pytest

import assignment


def private_names(obj):
    return sorted(vars(obj).keys())


def test1_player_getters():
    p = assignment.Player("Anu")
    assert p.GetName() == "Anu"
    assert p.GetScore() == 0


def test1_add_points():
    p = assignment.Player("Anu")
    p.AddPoints(10)
    p.AddPoints(5)
    assert p.GetScore() == 15
    other = assignment.Player("Bat")
    assert other.GetScore() == 0


def test1_attributes_are_private():
    p = assignment.Player("Anu")
    assert private_names(p) == ["_Player__Name", "_Player__Score"]


def test2_product_getters():
    p = assignment.Product("Pen", 1.5, 40)
    assert p.GetName() == "Pen"
    assert p.GetPrice() == 1.5
    assert p.GetStock() == 40
    assert private_names(p) == ["_Product__Name", "_Product__Price", "_Product__Stock"]


def test2_set_price():
    p = assignment.Product("Pen", 1.5, 40)
    assert p.SetPrice(2.25) == True
    assert p.GetPrice() == 2.25
    assert p.SetPrice(0) == False
    assert p.SetPrice(-3) == False
    assert p.GetPrice() == 2.25


def test2_set_stock():
    p = assignment.Product("Pen", 1.5, 40)
    assert p.SetStock(0) == True
    assert p.GetStock() == 0
    assert p.SetStock(25) == True
    assert p.SetStock(-1) == False
    assert p.GetStock() == 25


def test3_username_and_check():
    u = assignment.User("anu07", "secret123")
    assert u.GetUsername() == "anu07"
    assert u.CheckPassword("secret123") == True
    assert u.CheckPassword("Secret123") == False
    assert u.CheckPassword("") == False


def test3_password_is_hidden():
    u = assignment.User("anu07", "secret123")
    assert private_names(u) == ["_User__Password", "_User__Username"]
    assert not hasattr(u, "GetPassword")


def test3_set_password():
    u = assignment.User("anu07", "secret123")
    assert u.SetPassword("wrong", "newpass99") == False
    assert u.SetPassword("secret123", "short") == False
    assert u.CheckPassword("secret123") == True
    assert u.SetPassword("secret123", "newpass99") == True
    assert u.CheckPassword("newpass99") == True
    assert u.CheckPassword("secret123") == False
    assert u.SetPassword("newpass99", "12345678") == True


def test4_new_clock():
    c = assignment.Clock()
    assert c.GetTime() == "00:00"
    assert private_names(c) == ["_Clock__Hours", "_Clock__Minutes"]


def test4_set_time():
    c = assignment.Clock()
    assert c.SetTime(14, 30) == True
    assert c.GetTime() == "14:30"
    assert c.SetTime(9, 5) == True
    assert c.GetTime() == "09:05"
    assert c.SetTime(23, 59) == True
    assert c.GetTime() == "23:59"


def test4_set_time_invalid():
    c = assignment.Clock()
    c.SetTime(10, 15)
    assert c.SetTime(24, 0) == False
    assert c.SetTime(12, 60) == False
    assert c.SetTime(-1, 30) == False
    assert c.SetTime(8, -5) == False
    assert c.GetTime() == "10:15"


def test4_add_minute():
    c = assignment.Clock()
    c.AddMinute()
    assert c.GetTime() == "00:01"
    c.SetTime(9, 59)
    c.AddMinute()
    assert c.GetTime() == "10:00"
    c.SetTime(23, 59)
    c.AddMinute()
    assert c.GetTime() == "00:00"
