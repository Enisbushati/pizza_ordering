from app.main import PizzaOrder


def run():

    print("Welcome to Eno's Pizzeria napoletana!!\n")

    order = PizzaOrder()

    name = input("Please enter your name: ")
    order.set_customer_name(name)

    while True:
        print("\n Choose your pizza size ")
        print("1. Medium (110 Sek)")
        print("2. Larger (150 Sek)")

        size_choice = input("Enter choice 1 or 2 : ")

        try:
            order.choose_size(size_choice)
            break
        except ValueError as e:
            print(e)

    toppings_added = False
    while True:
        wants_toppings = input(
            "Would you like to add any toppings to your pizza? Type Yes or No pls : ").lower()

        if wants_toppings == "yes":
            print(
                "\nChoose a topping (please separate the numbers with a comma, like 1,2)")
            print("1. Cheese (25 Sek)")
            print("2. Parma ham (35 Sek)")
            print("3. Vegetables (25 Sek)")

            while True:
                input_choice = input("Your choice 1-3: ")
                topping_choices = input_choice.split(",")
                valid_choices = ["1", "2", "3"]
                cleaned_choices = []
                valid = True
                for choice in topping_choices:
                    choice = choice.strip()
                    if choice not in valid_choices:
                        valid = False
                        break
                    cleaned_choices.append(choice)
                if not cleaned_choices:
                    print("Please enter at least one number from 1 to 3.")
                    continue
                if not valid:
                    print(
                        "Invalid input! Please enter only numbers 1, 2, or 3. No letters or other characters.")
                    continue
                order.add_toppings(cleaned_choices)
                toppings_added = True
                break
            # After adding toppings, ask again in the next loop
        elif wants_toppings == "no":
            if not toppings_added:
                print("No toppings selected! \n")
            break
        else:
            print("Please enter Yes or No as an answer : ")

    print(" Order summary ")
    print(f"Costumer's name :{order.customer_name}")
    print(f"Pizza size : {order.size}")
    print(
        f"Toppings selected: {','.join(order.toppings) if order.toppings else None}")
    print(f"Total : {order.price} Sek to pay!")

    order.save_to_file()
    print("Thank you for your order!\n")
    print(" Your order has been registered !\n")

    ask_again = input(
        "Would you like to add more oreders ? (Yes or No? :)").lower()

    if ask_again == "yes":
        run()
    else:
        print(" Thank you for oredering from us! \n")


if __name__ == "__main__":
    run()
