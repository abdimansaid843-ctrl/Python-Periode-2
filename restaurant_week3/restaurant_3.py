# =============================================================================
# Assignment 3 - Restaurant with order list and total price
# Name: Abdirahman
#
# GOAL OF THIS FILE:
# menu-dict (prices), a list with every ordered dish, when choosing
# "3 - rond de bestelling af" the whole list is printed plus the total
# amount, while-loop with the main menu 1/2/3, invalid input
#
# The customer can order several dishes. When the customer picks option 3,
# he/she sees everything that was ordered and what it costs in total.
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

# A list keeps several values in order between square brackets [].
# We use it to keep track of everything the customer has ordered.
# Right now the list is still empty.
bestelling = []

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

# This function processes an order from the customer.
def doe_bestelling():
    print("\nWat wilt u bestellen?")
    # input() waits until the customer types something and returns it as text.
    # strip() removes extra spaces and lower() makes everything lowercase,
    # so "Pizza" and "pizza" count as the same dish.
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    # with 'in' you check if a key exists in the dictionary.
    if naam in menu:
        prijs = menu[naam]  # look up the price at key 'naam'
        # append() adds something to the end of the list.
        bestelling.append(naam)
        print(f"Het gerecht '{naam}' wordt besteld, de prijs is EUR {prijs:.2f}.")
    else:
        # else = when the condition is not true (dish does not exist).
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")

# This function prints the whole list of orders plus the total amount.
def rond_af():
    print("\n=== UW BESTELLING ===")

    # len() gives the length of the list (how many items are in it).
    if len(bestelling) == 0:
        print("U heeft nog niets besteld.")

    else:
        totaal = 0
        # now you only loop over the names in the list
        for gerecht in bestelling:
            prijs = menu[gerecht]  # look up the price per dish in the dictionary
            # += means: add it up and save the result again.
            totaal += prijs
            print(f"- {gerecht:<12} EUR {prijs:>6.2f}")

        print("-" * 24)
        print(f"{'TOTAAL':<12} EUR {totaal:>6.2f}")

    print("Bedankt en tot ziens bij Restaurant Abdirahman!")

# This function shows the main menu with the 3 options.
def toon_hoofdmenu():
    print("\n--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    print("-----------------")

# The welcome message with the name of the restaurant.
print("=" * 42)
print("  Welkom bij Restaurant Abdirahman!")
print("=" * 42)

# while = a loop. As long as the condition is True, the code below keeps
# repeating. This way the main menu keeps coming back until the customer
# picks option 3.
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3): ").strip()

    # match compares the input with several possibilities (like a chain of
    # if/else). Every 'case' is one possibility.
    match keuze:
        # option 1: show the menu
        case "1":
            toon_menu()

        # option 2: place an order
        case "2":
            doe_bestelling()

        # option 3: finish the order (show list + total)
        case "3":
            rond_af()
            # break stops the while-loop, so the program ends here.
            break

        # case _: is the fallback: anything that is not 1, 2 or 3 ends up here.
        case _:
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2 of 3).")
