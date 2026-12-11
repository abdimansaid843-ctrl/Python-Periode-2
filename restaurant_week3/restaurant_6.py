# Opdracht 6 - Restaurant met uitverkochte gerechten (set)
# Naam: Abdirahman
# Een set is een ongeordende collectie zonder dubbele waarden,
# handig om bij te houden welke gerechten uitverkocht zijn.

# menu dictionary: key = gerecht, value = prijs
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# set met de gerechten die uitverkocht zijn
uitverkocht = {"pizza", "ijs"}
#------------------------------------------------------------
# toont alle gerechten met hun prijs, uitverkocht wordt gemarkeerd
def toon_menu():
    print("\n========== MENU ==========")
    for gerecht, prijs in menu.items():
        if gerecht in uitverkocht:
            print(f"{gerecht:<12} EUR {prijs:>6.2f}  [UITVERKOCHT]")
        else:
            print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")
#------------------------------------------------------------
# klant typt de naam van een gerecht
def doe_bestelling():
    print("\nWat wilt u bestellen?")
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam not in menu:
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")
        return

    # controleer of het gerecht uitverkocht is
    if naam in uitverkocht:
        print(f"LET OP: {naam} is helaas UITVERKOCHT en kan niet besteld worden.")
        return

    prijs = menu[naam]
    print(f"Het gerecht '{naam}' wordt besteld, de prijs is EUR {prijs:.2f}.")
#------------------------------------------------------------
# het hoofdmenu met de 3 opties
def toon_hoofdmenu():
    print("\n--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    print("-----------------")
#------------------------------------------------------------
# welkomstboodschap met de naam van het restaurant
print("=" * 42)
print("  Welkom bij Restaurant Abdirahman!")
print("=" * 42)

# while loop om steeds het hoofdmenu weer te tonen
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3): ").strip()

    match keuze:
        # optie 1: toon het menu
        case "1":
            toon_menu()

        # optie 2: doe een bestelling
        case "2":
            doe_bestelling()

        # optie 3: rond de bestelling af
        case "3":
            print("Bedankt voor uw bestelling en tot ziens bij Restaurant Abdirahman!")
            break

        # ongeldige invoer
        case _:
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2 of 3).")
