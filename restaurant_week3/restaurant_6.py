# Assignment 6 - Restaurant with sold out dishes (set) - Abdirahman
#
# WHAT THIS FILE DOES:
# Some dishes are sold out (pizza and ice cream).
# The menu marks them with [UITVERKOCHT] and if you try to order one
# you get a warning instead of an order.

# A comment = a note for humans. Python skips these lines.
# A dict = a list of named slots. Key = dish name, value = the price.
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# A set = a bag of unique values in { }. Nothing can be in it twice.
# We use it as the "sold out" list.
uitverkocht = {"pizza", "ijs"}

# def = "make a function". A function = a chunk of code saved under a name,
# so you can reuse it just by calling that name. (The other functions below
# work the same way, no need to explain again.)
def toon_menu():
    print("\n========== MENU ==========")  # print = show text on screen
    for gerecht, prijs in menu.items():  # go through every dish + its price
        if gerecht in uitverkocht:  # "in" = is it in the sold out bag?
            # f-string = text with holes you drop values into.
            # {:<12} = pad name to 12 spaces | {:>6.2f} = price with 2 decimals
            print(f"{gerecht:<12} EUR {prijs:>6.2f}  [UITVERKOCHT]")
        else:
            print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")

def doe_bestelling():  # (def explained above)
    print("\nWat wilt u bestellen?")
    # input = let the user type something | strip = cut off spaces
    # lower = make everything lowercase, so "Pizza" = "pizza"
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam not in menu:  # not in = this dish is NOT in the dict
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")
        return  # return = stop this function now

    if naam in uitverkocht:  # sold out? warn and stop
        print(f"LET OP: {naam} is helaas UITVERKOCHT en kan niet besteld worden.")
        return

    prijs = menu[naam]  # grab the price of that dish
    print(f"Het gerecht '{naam}' wordt besteld, de prijs is EUR {prijs:.2f}.")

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

        case "3":  # choice 3 = quit
            print("Bedankt voor uw bestelling en tot ziens bij Restaurant Abdirahman!")
            break  # break = jump out of the loop, program ends

        case _:  # _ = "anything else" = invalid input
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2 of 3).")
