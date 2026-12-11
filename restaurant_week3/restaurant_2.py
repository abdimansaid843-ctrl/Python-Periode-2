# Opdracht 2 - Restaurant met bereidingstijd (tuple)
# Naam: Abdirahman
# Een tuple is een onveranderlijke lijst, hier zit in de value:
# (prijs, bereidingstijd in minuten)

# menu dictionary: key = gerecht, value = tuple (prijs, bereidingstijd)
menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 5),
    "pasta": (11.00, 12),
    "salade": (8.50, 4),
    "ijs": (4.50, 2)
}
#------------------------------------------------------------
# toont alle gerechten met prijs en bereidingstijd
def toon_menu():
    print("\n================= MENU =================")
    for gerecht, (prijs, tijd) in menu.items():
        print(f"{gerecht:<10} EUR {prijs:>6.2f}   klaar in {tijd} minuten")
    print("========================================")
#------------------------------------------------------------
# klant typt de naam van een gerecht
def doe_bestelling():
    print("\nWat wilt u bestellen?")
    naam = input("Typ de naam van het gerecht: ").strip().lower()

    if naam in menu:
        prijs, tijd = menu[naam]
        print(f"Het gerecht '{naam}' wordt besteld.")
        print(f"De prijs is EUR {prijs:.2f}.")
        print(f"De bereidingstijd is {tijd} minuten.")
    else:
        print(f"Het gerecht '{naam}' bestaat helaas niet op het menu.")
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
