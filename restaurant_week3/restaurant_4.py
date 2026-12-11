# Assignment 4 - Restaurant with extra option "show current order" - Abdirahman
#
# GOAL: menu dict with prices, list of ordered dishes, extra option
# "3 - toon bestelling tot nu toe", option 4 quits and shows list + total.
# The main menu now has 4 options. You can check your order mid-program
# without quitting.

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

def toon_bestelling():  # def explained above
    print("\n=== BESTELLING TOT NU TOE ===")

    if len(bestelling) == 0:  # len = how many items in the list
        print("U heeft nog niets besteld.")
        return  # return = leave this function now (back to menu)

    totaal = 0
    for gerecht in bestelling:  # loop over all ordered dishes
        prijs = menu[gerecht]  # get the price of this dish
        totaal += prijs  # += = add and save
        print(f"- {gerecht:<12} EUR {prijs:>6.2f}")

    print("-" * 26)
    print(f"{'TOTAAL':<12} EUR {totaal:>6.2f}")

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

        case "3":  # show current order (keep going)
            toon_bestelling()

        case "4":  # quit and show the bill
            rond_af()
            break  # break = exit the loop, program ends

        case _:  # _ = anything else = invalid input
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2, 3 of 4).")
