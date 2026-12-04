# menu van het restaurant
menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}

# functie om het menu te tonen

def toon_menu():
    print("\n--- MENU ---")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<15} € {prijs:.2f}")
    print("------------")

# functie om de bestelling te doen
def doe_bestelling():
    bestelling = input("\nWat wilt u bestellen? ").lower()

    if bestelling in menu:
        prijs = menu[bestelling]
        print(f"\nUw bestelling: {bestelling} is geplaatst!")
        print(f"De prijs is € {prijs:.2f}")
    else:
        print("\nDit gerecht staat helaas niet op het menu.")

# Welkom bericht
print("Welkom bij Restaurant Kaan!")

# hoofdprogramma
while True:
    print("\n--- HOOFDMENU ---")
    print("1. - Toon het menu")
    print("2. - Doe een bestelling")
    print("3. - Rond de bestelling af")

    keuze = input("\nMaak uw keuze (1, 2 of 3): ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        print("\nBedankt voor uw bezoek aan Restaurant Kaan!")
        print("Tot ziens!")
        break

    else:
        print("\nOngeldige invoer. Kies alstublieft 1, 2 of 3.")