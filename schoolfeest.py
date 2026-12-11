# Schoolfeest
aanmeldingen = set()
playlist = []
status = {}

def toon_menu():
    print("\n=========== SCHOOLFEEST ===========")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe aan de playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")
    print("=====================================")


def registreer_aanmeldingen():
    namen = input("Geef de namen door (gescheiden door komma's): ")

    nieuwe_namen = namen.split(",")

    for naam in nieuwe_namen:
        naam = naam.strip()

        if naam == "":
            continue

        if naam in aanmeldingen:
            print(f"{naam} is al aangemeld.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(f"{naam} is aangemeld!")


def bekijk_aanmeldingen():
    print("\n--- AANMELDINGEN ---")

    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
    else:
        for naam in sorted(aanmeldingen):
            print(naam)


def voeg_nummer_toe():
    titel = input("Wat is de titel van het nummer? ")
    artiest = input("Wie is de artiest? ")

    playlist.append((artiest, titel))

    print(f"{titel} van {artiest} is toegevoegd aan de playlist.")


def bekijk_playlist():
    print("\n--- PLAYLIST ---")

    if not playlist:
        print("De playlist is nog leeg.")
    else:
        for nummer in playlist:
            artiest, titel = nummer
            print(f"{titel} - {artiest}")


def verwerk_betaling():
    naam = input("Voor wie is er betaald? ").strip()

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)
        print(f"De betaling van {naam} is verwerkt.")
    else:
        print(f"{naam} is niet aangemeld.")


def verwerk_aanwezigheid():
    naam = input("Wie is aangekomen op het feest? ").strip()

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)
        print(f"{naam} is als aanwezig geregistreerd.")
    else:
        print(f"{naam} is niet aangemeld.")


def bekijk_status():
    naam = input("Van wie wil je de status bekijken? ").strip()

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]

        print(f"\nStatus van {naam}:")
        print("Aangemeld: Ja")
        print(f"Betaald: {'Ja' if betaald else 'Nee'}")
        print(f"Aanwezig: {'Ja' if aanwezig else 'Nee'}")
    else:
        print(f"{naam} is niet aangemeld.")


# Hoofdprogramma
while True:
    toon_menu()

    keuze = input("Maak een keuze (1-8): ")

    match keuze:
        case "1":
            registreer_aanmeldingen()
        case "2":
            bekijk_aanmeldingen()
        case "3":
            voeg_nummer_toe()
        case "4":
            bekijk_playlist()
        case "5":
            verwerk_betaling()
        case "6":
            verwerk_aanwezigheid()
        case "7":
            bekijk_status()
        case "8":
            print("Het programma wordt afgesloten. Veel plezier op het feest!")
            break
        case _:
            print("Ongeldige keuze. Kies een nummer van 1 t/m 8.")