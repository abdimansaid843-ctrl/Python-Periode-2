# Assignment 2 - Restaurant with preparation time - Abdirahman
#
# GOAL: menu dict where the value is a tuple (price + prep time), the menu
# shows the prep time, and ordering shows price AND prep time.
# The customer sees how long each dish takes to make.

# comment = text python ignores
# dict = key/value pairs | key = dish, value = tuple
# tuple = list that can't change, between ( ) here: (price, minutes)
menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 4),
    "ijs": (4.50, 2)
}

# def = make a function (a named piece of code you can call later)
def toon_menu():
    print("\n================= MENU =================")  # print = show text
    # loop through dishes, unpack tuple: (price, time) in one go
    for gerecht, (prijs, tijd) in menu.items():
        # f-string = put values in text | {:<10} pad right, {:>6.2f} = 2 decimals
        print(f"{gerecht:<10} EUR {prijs:>6.2f}   klaar in {tijd} minuten")
    print("========================================")

def doe_bestelling():  # def explained above
    print("\nWat wilt u bestellen?")
    # input = wait for typing | strip = remove spaces | lower = lowercase
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam in menu:  # "in" = does this key exist?
        prijs, tijd = menu[naam]  # unpack tuple into price and time
        print(f"Het gerecht '{naam}' wordt besteld.")
        print(f"De prijs is EUR {prijs:.2f}.")
        print(f"De bereidingstijd is {tijd} minuten.")
    else:  # else = if not
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")

def toon_hoofdmenu():  # def explained above
    print("\n--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    print("-----------------")

# welcome message with the restaurant name
print("=" * 42)
print("  Welkom bij Restaurant Abdirahman!")
print("=" * 42)

# while True = loop forever (until break)
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3): ").strip()

    # match = check the input, each case = one option
    match keuze:
        case "1":  # show the menu
            toon_menu()

        case "2":  # place an order
            doe_bestelling()

        case "3":  # quit
            print("Bedankt voor uw bestelling en tot ziens bij Restaurant Abdirahman!")
            break  # break = exit the loop, program ends

        case _:  # _ = anything else = invalid input
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2 of 3).")
