# Opdracht 5 - Restaurant met porties per gerecht
# Naam: Abdirahman

# menu dictionary: key = gerecht, value = prijs
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# dictionary met de bestelling: key = gerecht, value = aantal porties
bestelling = {}
#------------------------------------------------------------
# toont alle gerechten met hun prijs
def toon_menu():
    print("\n========== MENU ==========")
    for gerecht, prijs in menu.items():
        print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")
#------------------------------------------------------------
# toont de hele bestelling netjes, inclusief totaalbedrag
def toon_bestelling():
    print("\n=== BESTELLING TOT NU TOE ===")

    if len(bestelling) == 0:
        print("U heeft nog niets besteld.")
        return

    totaal = 0
    for gerecht, porties in bestelling.items():
        prijs = menu[gerecht] * porties
        totaal += prijs
        print(f"{porties}x {gerecht:<10} EUR {prijs:>6.2f}")

    print("-" * 26)
    print(f"{'TOTAAL':<14} EUR {totaal:>6.2f}")
#------------------------------------------------------------
# klant typt de naam van een gerecht en het aantal porties
def doe_bestelling():
    print("\nWat wilt u bestellen?")
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam not in menu:
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")
        return

    invoer = input(f"Hoeveel porties {naam} wilt u? ").strip()

    if not invoer.isdigit() or int(invoer) <= 0:
        print("Ongeldige invoer! Voer een geldig aantal porties in.")
        return

    porties = int(invoer)
    prijs = menu[naam]

    # het gerecht staat al in de bestelling, dan optellen
    if naam in bestelling:
        bestelling[naam] += porties
        print(f"U heeft nu {bestelling[naam]} porties {naam} besteld.")
    else:
        bestelling[naam] = porties
        print(f"U heeft {porties} porties {naam} besteld, de prijs is EUR {prijs:.2f} per portie.")

    # laat de hele bestelling netjes zien
    toon_bestelling()
#------------------------------------------------------------
# rond de bestelling af
def rond_af():
    toon_bestelling()
    print("Bedankt en tot ziens bij Restaurant Abdirahman!")
#------------------------------------------------------------
# het hoofdmenu met de 4 opties
def toon_hoofdmenu():
    print("\n--- HOOFDMENU ---")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - toon bestelling tot nu toe")
    print("4 - rond de bestelling af")
    print("-----------------")
#------------------------------------------------------------
# welkomstboodschap met de naam van het restaurant
print("=" * 42)
print("  Welkom bij Restaurant Abdirahman!")
print("=" * 42)

# while loop om steeds het hoofdmenu weer te tonen
while True:

    toon_hoofdmenu()
    keuze = input("Wat wilt u doen? (1/2/3/4): ").strip()

    match keuze:
        # optie 1: toon het menu
        case "1":
            toon_menu()

        # optie 2: doe een bestelling
        case "2":
            doe_bestelling()

        # optie 3: toon de bestelling tot nu toe
        case "3":
            toon_bestelling()

        # optie 4: rond de bestelling af
        case "4":
            rond_af()
            break

        # ongeldige invoer
        case _:
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2, 3 of 4).")
