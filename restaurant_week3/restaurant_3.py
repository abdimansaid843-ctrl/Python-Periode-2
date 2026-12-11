# Assignment 3 - Restaurant with order list and total - Abdirahman
#
# GOAL: menu dict with prices, a list of everything ordered, when choosing
# option 3 the whole list is printed plus the total amount.
# The customer can order several dishes and sees the bill at the end.

# comment = text python ignores
# dict = key/value pairs | key = dish, value = price
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# list = values in order, between [ ] | empty for now
bestelling = []

# def = make a function (a named piece of code you can call later)
def toon_menu():
    print("\n========== MENU ==========")  # print = show text on screen
    # loop through every dish with its price
    for gerecht, prijs in menu.items():
        # f-string = put values in text | {:<12} pad right, {:>6.2f} = 2 decimals
        print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")

def doe_bestelling():  # def explained above
    print("\nWat wilt u bestellen?")
    # input = wait for typing | strip = remove spaces | lower = lowercase
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam in menu:  # "in" = does this key exist?
        prijs = menu[naam]  # get the price of this dish
        bestelling.append(naam)  # append = add to the end of the list
        print(f"Het gerecht '{naam}' wordt besteld, de prijs is EUR {prijs:.2f}.")
    else:  # else = if not
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")

def rond_af():  # def explained above
    print("\n=== UW BESTELLING ===")

    if len(bestelling) == 0:  # len = how many items in the list
        print("U heeft nog niets besteld.")

    else:
        totaal = 0
        for gerecht in bestelling:  # loop over all ordered dishes
            prijs = menu[gerecht]  # get the price of this dish
            totaal += prijs  # += = add and save
            print(f"- {gerecht:<12} EUR {prijs:>6.2f}")

        print("-" * 24)
        print(f"{'TOTAAL':<12} EUR {totaal:>6.2f}")

    print("Bedankt en tot ziens bij Restaurant Abdirahman!")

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

        case "3":  # quit and show the bill
            rond_af()
            break  # break = exit the loop, program ends

        case _:  # _ = anything else = invalid input
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2 of 3).")
