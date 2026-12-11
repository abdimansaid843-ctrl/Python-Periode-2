# Assignment 5 - Restaurant with portions per dish - Abdirahman
#
# GOAL: menu dict with prices, a dict that counts portions per dish, the
# customer is asked how many portions, ordering the same dish again adds
# up neatly (2x + 3x = 5x), main menu 1/2/3/4.
# Order the same dish twice and it becomes one line: 5x pizza.

# comment = text python ignores
# dict = key/value pairs | key = dish, value = price
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# same idea, but: key = dish, value = number of portions
# (a key only exists once, so ordering twice adds up instead of doubling)
bestelling = {}

# def = make a function (a named piece of code you can call later)
def toon_menu():
    print("\n========== MENU ==========")  # print = show text on screen
    # loop through every dish with its price
    for gerecht, prijs in menu.items():
        # f-string = put values in text | {:<12} pad right, {:>6.2f} = 2 decimals
        print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")

def toon_bestelling():  # def explained above
    print("\n=== BESTELLING TOT NU TOE ===")

    if len(bestelling) == 0:  # len = how many items in the dict
        print("U heeft nog niets besteld.")
        return  # return = leave this function now (back to menu)

    totaal = 0
    for gerecht, porties in bestelling.items():  # loop: dish + portions
        prijs = menu[gerecht] * porties  # price x portions
        totaal += prijs  # += = add and save
        print(f"{porties}x {gerecht:<10} EUR {prijs:>6.2f}")

    print("-" * 26)
    print(f"{'TOTAAL':<14} EUR {totaal:>6.2f}")

def doe_bestelling():  # def explained above
    print("\nWat wilt u bestellen?")
    # input = wait for typing | strip = remove spaces | lower = lowercase
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam not in menu:  # not in = this key does NOT exist
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")
        return  # return = leave this function now

    invoer = input(f"Hoeveel porties {naam} wilt u? ").strip()

    # isdigit = only digits? | int = turn text into a number
    if not invoer.isdigit() or int(invoer) <= 0:
        print("Ongeldige invoer! Voer een geldig aantal porties in.")
        return

    porties = int(invoer)
    prijs = menu[naam]

    if naam in bestelling:  # dish already ordered?
        bestelling[naam] += porties  # add the new portions
        print(f"U heeft nu {bestelling[naam]} porties {naam} besteld.")
    else:
        bestelling[naam] = porties  # new dish: key + value
        print(f"U heeft {porties} porties {naam} besteld, de prijs is EUR {prijs:.2f} per portie.")

    toon_bestelling()  # show the whole order right away

def rond_af():  # def explained above
    toon_bestelling()
    print("Bedankt en tot ziens bij Restaurant Abdirahman!")

def toon_hoofdmenu():  # def explained above
    print("\n--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - toon bestelling tot nu toe")
    print("4 - rond de bestelling af")
    print("-----------------")

# welcome message with the restaurant name
print("=" * 42)
print("  Welkom bij Restaurant Abdirahman!")
print("=" * 42)

# while True = loop forever (until break)
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3/4): ").strip()

    # match = check the input, each case = one option
    match keuze:
        case "1":  # show the menu
            toon_menu()

        case "2":  # place an order
            doe_bestelling()

        case "3":  # show current order
            toon_bestelling()

        case "4":  # quit and show the bill
            rond_af()
            break  # break = exit the loop, program ends

        case _:  # _ = anything else = invalid input
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2, 3 of 4).")
