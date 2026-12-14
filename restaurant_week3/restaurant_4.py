# Assignment 4 - Restaurant with extra option "show current order" - Abdirahman
#
# WHAT THIS FILE DOES:
# Same as assignment 3, but with an EXTRA menu choice:
#   1 = show the food list
#   2 = order a dish
#   3 = show what I ordered so far (without quitting)
#   4 = quit and print the bill
# So the customer can peek at his order mid-program.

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

def toon_bestelling():  # (def explained above)
    print("\n=== BESTELLING TOT NU TOE ===")

    if len(bestelling) == 0:  # len = count how many are in the list
        print("U heeft nog niets besteld.")
        return  # return = stop this function now, jump back to the menu

    totaal = 0
    for gerecht in bestelling:  # walk through the ordered dishes
        prijs = menu[gerecht]  # grab this dish's price
        totaal += prijs  # += = add it, then save the result
        print(f"- {gerecht:<12} EUR {prijs:>6.2f}")

    print("-" * 26)
    print(f"{'TOTAAL':<12} EUR {totaal:>6.2f}")

def rond_af():  # (def explained above)
    toon_bestelling()  # reuse the function above instead of copying it
    print("Bedankt en tot ziens bij Restaurant Abdirahman!")

def toon_hoofdmenu():  # (def explained above)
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

# while True = repeat forever. The break below is the only way out.
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3/4): ").strip()

    # match = see what the user typed, jump to the matching case
    match keuze:
        case "1":  # choice 1 = show the menu
            toon_menu()

        case "2":  # choice 2 = order a dish
            doe_bestelling()

        case "3":  # choice 3 = peek at the order, keep going
            toon_bestelling()

        case "4":  # choice 4 = quit and print the bill
            rond_af()
            break  # break = jump out of the loop, program ends

        case _:  # _ = "anything else" = invalid input
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2, 3 of 4).")
