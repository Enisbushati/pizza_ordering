import json
import pytest
from app.main import PizzaOrder


def test_set_customer_name():
    order = PizzaOrder()
    order.set_customer_name("     john doe")
    assert order.customer_name == "John Doe"
    order.set_customer_name("ALICE")
    assert order.customer_name == "Alice"


def test_choose_size_valid():
    order = PizzaOrder()
    order.choose_size("1")
    assert order.size == "Medium"
    assert order.price == 110
    order.choose_size("2")
    assert order.size == "Large"
    assert order.price == 260
    order.choose_size("1")
    assert order.size == "Medium"
    order.choose_size("1")
    assert order.price == 480


def test_add_toppings():
    order = PizzaOrder()
    order.add_toppings(["1", "2"])
    assert order.toppings == ["Cheese", "Parma ham"]
    assert order.price == 60
    order.add_toppings(["3"])
    assert order.toppings == ["Cheese", "Parma ham", "Vegetables"]
    assert order.price == 85
