# Assignment 3 - Restaurant with order list and total - Abdirahman
#
# WHAT THIS FILE DOES:
# Remembers every dish the customer orders in a list.
# Choosing option 3 prints the whole list plus the total price.
# So the customer gets a bill at the end.

# A comment = a note for humans. Python skips these lines.
# A dict = a list of named slots. Key = dish name, value = the price.
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# A list = values in a row, in [ ]. Empty for now, we fill it later.
bestelling = []

# def = "make a function". A function = a chunk of code saved under a name,
# so you can reuse it just by calling that name. (The other functions below
# work the same way, no need to explain again.)
def toon_menu():
    print("\n========== MENU ==========")  # print = show text on screen
    for gerecht, prijs in menu.items():  # go through every dish + its price
        # f-string = text with holes you drop values into.
        # {:<12} = pad the name to 12 spaces | {:>6.2f} = price with 2 decimals
        print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")

def doe_bestelling():  # (def explained above)
    print("\nWat wilt u bestellen?")
    # input = let the user type something | strip = cut off spaces
    # lower = make everything lowercase, so "Pizza" = "pizza"
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam in menu:  # "in" = is this dish in the dict?
        prijs = menu[naam]  # grab the price of that dish
        bestelling.append(naam)  # append = stick it onto the end of the list
        print(f"Het gerecht '{naam}' wordt besteld, de prijs is EUR {prijs:.2f}.")
    else:  # else = if it's NOT in there
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")

def rond_af():  # (def explained above)
    print("\n=== UW BESTELLING ===")

    if len(bestelling) == 0:  # len = count how many are in the list
        print("U heeft nog niets besteld.")

    else:
        totaal = 0
        for gerecht in bestelling:  # walk through the ordered dishes
            prijs = menu[gerecht]  # grab this dish's price
            totaal += prijs  # += = add it, then save the result
            print(f"- {gerecht:<12} EUR {prijs:>6.2f}")

        print("-" * 24)
        print(f"{'TOTAAL':<12} EUR {totaal:>6.2f}")

    print("Bedankt en tot ziens bij Restaurant Abdirahman!")

def toon_hoofdmenu():  # (def explained above)
    print("\n--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    print("-----------------")

# welcome message with the restaurant name
print("=" * 42)
print("  Welkom bij Restaurant Abdirahman!")
print("=" * 42)

# while True = repeat forever. The break below is the only way out.
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3): ").strip()

    # match = see what the user typed, jump to the matching case
    match keuze:
        case "1":  # choice 1 = show the menu
            toon_menu()

        case "2":  # choice 2 = order a dish
            doe_bestelling()

        case "3":  # choice 3 = quit and print the bill
            rond_af()
            break  # break = jump out of the loop, program ends

        case _:  # _ = "anything else" = invalid input
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2 of 3).")
