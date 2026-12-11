# =============================================================================
# Assignment 5 - Restaurant with portions per dish
# Name: Abdirahman
#
# GOAL OF THIS FILE:
# menu-dict (prices), a dictionary that tracks the number of portions per
# dish, when ordering the customer is asked how many portions he/she wants,
# ordering the same dish twice is merged neatly (2x + 3x = 5x),
# while-loop with the main menu 1/2/3/4, invalid input
#
# The customer picks a dish and says how many portions he/she wants.
# If the same dish is ordered again the amount is added up and the whole
# order is printed neatly with the total amount.
# =============================================================================

# Everything after a # is a comment: python does not read that line, it is
# only an explanation for whoever reads the code.

# This is a dictionary (dict): a collection of keys with corresponding
# values. The key = the name of the dish, the value = the price.
# That way you can look up the price of a dish later with menu[name].
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# This is also a dictionary, but with a different purpose: key = dish,
# value = number of portions. Because a key can only appear once, the same
# dish never gets listed separately, it gets added up instead.
bestelling = {}

# def = define a function: a block of code with a name that you can call
# later on. This first function shows the menu. (The functions below also
# use 'def', but that does not need to be explained again.)
def toon_menu():
    # print() shows text on the screen.
    print("\n========== MENU ==========")
    # items() gives all key-value pairs of the dictionary, so a for-loop
    # can walk through the dishes AND their prices.
    for gerecht, prijs in menu.items():
        # An f-string (text between f"...") lets you fill in values.
        # {:<12} = align left on 12 characters, {:>6.2f} = number with 2 decimals.
        print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")

# This function prints the whole order neatly, including the total amount.
def toon_bestelling():
    print("\n=== BESTELLING TOT NU TOE ===")

    # len() gives the number of items in the dictionary.
    if len(bestelling) == 0:
        print("U heeft nog niets besteld.")
        # return stops this function right away and goes back to the main menu.
        return

    totaal = 0
    # items() gives dish + number of portions here, so you can calculate
    # price x portions.
    for gerecht, porties in bestelling.items():
        prijs = menu[gerecht] * porties
        # += means: add it up and save the result again.
        totaal += prijs
        print(f"{porties}x {gerecht:<10} EUR {prijs:>6.2f}")

    print("-" * 26)
    print(f"{'TOTAAL':<14} EUR {totaal:>6.2f}")

# This function processes an order from the customer.
def doe_bestelling():
    print("\nWat wilt u bestellen?")
    # input() waits until the customer types something and returns it as text.
    # strip() removes extra spaces and lower() makes everything lowercase,
    # so "Pizza" and "pizza" count as the same dish.
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    # 'not in' is the opposite of 'in': the key is NOT in the dictionary.
    if naam not in menu:
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")
        # return stops this function right away, so we do not continue.
        return

    invoer = input(f"Hoeveel porties {naam} wilt u? ").strip()

    # isdigit() checks if the input contains only digits and int() converts
    # the text into a number so you can calculate with it.
    if not invoer.isdigit() or int(invoer) <= 0:
        print("Ongeldige invoer! Voer een geldig aantal porties in.")
        return

    porties = int(invoer)
    prijs = menu[naam]

    # if the dish is already in the order, we add the portions to it
    if naam in bestelling:
        bestelling[naam] += porties  # increase the value in the dictionary
        print(f"U heeft nu {bestelling[naam]} porties {naam} besteld.")
    else:
        # add a new key with a value to the dictionary
        bestelling[naam] = porties
        print(f"U heeft {porties} porties {naam} besteld, de prijs is EUR {prijs:.2f} per portie.")

    # show the whole order neatly right away
    toon_bestelling()

# This function finishes the order (shows everything and says goodbye).
def rond_af():
    toon_bestelling()
    print("Bedankt en tot ziens bij Restaurant Abdirahman!")

# This function shows the main menu with the 4 options.
def toon_hoofdmenu():
    print("\n--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - toon bestelling tot nu toe")
    print("4 - rond de bestelling af")
    print("-----------------")

# The welcome message with the name of the restaurant.
print("=" * 42)
print("  Welkom bij Restaurant Abdirahman!")
print("=" * 42)

# while = a loop. As long as the condition is True, the code below keeps
# repeating. This way the main menu keeps coming back until the customer
# picks option 4.
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3/4): ").strip()

    # match compares the input with several possibilities (like a chain of
    # if/else). Every 'case' is one possibility.
    match keuze:
        # option 1: show the menu
        case "1":
            toon_menu()

        # option 2: place an order
        case "2":
            doe_bestelling()

        # option 3: show the current order
        case "3":
            toon_bestelling()

        # option 4: finish the order
        case "4":
            rond_af()
            # break stops the while-loop, so the program ends here.
            break

        # case _: is the fallback: anything that is not 1, 2, 3 or 4 ends up here.
        case _:
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2, 3 of 4).")
