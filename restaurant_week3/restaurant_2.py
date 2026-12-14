# Assignment 2 - Restaurant with preparation time - Abdirahman
#
# WHAT THIS FILE DOES:
# Every dish now stores TWO numbers: price AND how many minutes it takes.
# The menu shows both, and when you order you see the time too.

# A comment = a note for humans. Python skips these lines.
# A dict = a list of named slots. Key = dish name.
# A tuple = a tiny list that can't be changed, in ( ). Here it holds
# (price, minutes), so one value carries two numbers at once.
menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 4),
    "ijs": (4.50, 2)
}

# def = "make a function". A function = a chunk of code saved under a name,
# so you can reuse it just by calling that name. (The other functions below
# work the same way, no need to explain again.)
def toon_menu():
    print("\n================= MENU =================")  # print = show text
    # Go through every dish. The (prijs, tijd) part opens the tuple:
    # first number goes to prijs, second one to tijd.
    for gerecht, (prijs, tijd) in menu.items():
        # f-string = text with holes you drop values into.
        # {:<10} = pad name to 10 spaces | {:>6.2f} = number with 2 decimals
        print(f"{gerecht:<10} EUR {prijs:>6.2f}   klaar in {tijd} minuten")
    print("========================================")

def doe_bestelling():  # (def explained above)
    print("\nWat wilt u bestellen?")
    # input = let the user type something | strip = cut off spaces
    # lower = make everything lowercase, so "Pizza" = "pizza"
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam in menu:  # "in" = is this dish in the dict?
        prijs, tijd = menu[naam]  # open the tuple into 2 variables
        print(f"Het gerecht '{naam}' wordt besteld.")
        print(f"De prijs is EUR {prijs:.2f}.")
        print(f"De bereidingstijd is {tijd} minuten.")
    else:  # else = if it's NOT in there
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")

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
