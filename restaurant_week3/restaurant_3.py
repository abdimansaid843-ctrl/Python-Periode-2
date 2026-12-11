# Opdracht 3 - Restaurant met bestellijst en totaalbedrag
# Naam: Abdirahman

# menu dictionary: key = gerecht, value = prijs
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# lijst waarin we bijhouden wat de klant allemaal besteld heeft
bestelling = []
#------------------------------------------------------------
# toont alle gerechten met hun prijs
def toon_menu():
    print("\n========== MENU ==========")
    for gerecht, prijs in menu.items():
        print(f"{gerecht:<12} EUR {prijs:>6.2f}")
    print("==========================")
#------------------------------------------------------------
# klant typt de naam van een gerecht
def doe_bestelling():
    print("\nWat wilt u bestellen?")
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam in menu:
        prijs = menu[naam]
        bestelling.append(naam)
        print(f"Het gerecht '{naam}' wordt besteld, de prijs is EUR {prijs:.2f}.")
    else:
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")
#------------------------------------------------------------
# print de hele lijst met bestellingen plus het totaalbedrag
def rond_af():
    print("\n=== UW BESTELLING ===")

    if len(bestelling) == 0:
        print("U heeft nog niets besteld.")

    else:
        totaal = 0
        for gerecht in bestelling:
            prijs = menu[gerecht]
            totaal += prijs
            print(f"- {gerecht:<12} EUR {prijs:>6.2f}")

        print("-" * 24)
        print(f"{'TOTAAL':<12} EUR {totaal:>6.2f}")

    print("Bedankt en tot ziens bij Restaurant Abdirahman!")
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

        # optie 3: rond de bestelling af (toon lijst + totaal)
        case "3":
            rond_af()
            break

        # ongeldige invoer
        case _:
            print("Ongeldige invoer! Voer een geldig cijfer in (1, 2 of 3).")
