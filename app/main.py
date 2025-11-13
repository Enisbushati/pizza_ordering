import json
import os


class PizzaOrder:
    def __init__(self):

        self.customer_name = ""
        self.size = ""
        self.toppings = []
        self.price = 0

    def set_customer_name(self, name):
        self.customer_name = name.strip().title()

    def choose_size(self, size_choice):

        sizes = {"1": ("Medium", 110), "2": ("Large", 150)}

        if size_choice not in sizes:
            raise ValueError("Invalid input!! Please enter number 1 or 2 : ")
        self.size, base_price = sizes[size_choice]
        self.price += base_price

    def add_toppings(self, toppings_choices):

        available_toppings = {

            "1": ("Cheese", 25),
            "2": ("Parma ham", 35),
            "3": ("Vegetables", 25)

        }
        for choice in toppings_choices:
            if choice in available_toppings:
                topping, price = available_toppings[choice]
                self.toppings.append(topping)
                self.price += price

    def save_to_file(self, filename="db.json"):

        data = []
        if os.path.exists(filename):
            with open(filename, "r") as file:
                try:
                    data = json.load(file)

                except json.JSONDecodeError:
                    data = []
        data.append(
            {
                "name": self.customer_name,
                "size": self.size,
                "toppings": self.toppings,
                "price": self.price,
            }
        )
        with open(filename, "w") as file:

            json.dump(data, file, indent=4)
