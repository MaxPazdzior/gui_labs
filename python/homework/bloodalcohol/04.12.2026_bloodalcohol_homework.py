# ==============================================================================

# 2. Blutalkoholkonzentration

# Mit der Widmark-Formel lässt sich die Blutalkoholkonzentration abschätzen:
# c = A / (m * r)    mit    A = V * ε * ρ

# wobei:
# c:  Alkoholkonzentration im Blut in [g/kg]
# A:  aufgenommene Masse des Alkohols in [g]
# r:  Verteilungsfaktor im Körper - Männer: r ≈ 0,7 - Frauen: r ≈ 0,6
# m:  Masse der Person in [kg]
# V:  Volumen des Getränks in [ml]
# ε:  Alkoholvolumenanteil in [%], z.B. Bier ≈ 0,05 (5 %)
# ρ:  Dichte von Alkohol [g/ml], ρ = 0,8 g/ml

# Aufgabe:
# Es ist ein Programm zu erstellen, das die Blutalkoholkonzentration mit der 
# Widmark-Formel berechnet.

# Testfall 1:
# Ein 80 kg schwerer Mann (r ≈ 0,7) trinkt eine 0,5 l-Flasche Bier (ε_Bier = 0,05) 
# => c = 0,35714 g/kg ≈ 0,36 g/kg oder 0,36 Promille

# ==============================================================================

# r = 0.0
# m = 0
# V = 0.0
# e = 0.05
# p = 0.8

# ==============================================================================

import json

def promillerechner(r, m, V, e):
    p = 0.8
    A = V * e * p
    c = A / (m * r)
    return c

while True:
    frage = input("Möchtest du [1] Mit den Daten aus der json Datei rechnen, oder [2] Die Daten Manuell eingeben?\n")

    if frage == "1":
        with open("GUI/Python/testdaten.json", "r", encoding="utf-8") as datei:
            daten = json.load(datei)

        for nummer, eintrag in enumerate(daten, start=1):
            geschlecht = eintrag["geschlecht"].capitalize()
            m = eintrag["gewicht"]
            V = eintrag["volumen"]
            getraenk = eintrag["getraenk"].capitalize()

            if geschlecht == "Mann":
                r = 0.7
            elif geschlecht == "Frau":
                r = 0.6
            else:
                print(f"Datensatz {nummer}: Unbekanntes Geschlecht ({geschlecht}) übersprungen.")
                continue

            if getraenk == "Bier":
                e = 0.05
            elif getraenk == "Wein":
                e = 0.12
            elif getraenk == "Scotch":
                e = 0.46
            else:
                print(f"Datensatz {nummer}: Unbekanntes Getränk ({getraenk}) übersprungen.")
                continue

            ergebnis = promillerechner(r, m, V, e)
            print(f"Test {nummer:02d} | {geschlecht:4s} | {m} kg | {V:4d} ml {getraenk:6s} -> {ergebnis:.2f} Promille")

        break

    elif frage == "2":
        while True:
            geschlecht = input("Bist du ein Mann oder eine Frau?\n").capitalize()

            if geschlecht == "Mann":
                r = 0.7
                break
            elif geschlecht == "Frau":
                r = 0.6
                break
            else:
                print("Fehler. Dieses Geschlecht existiert nicht. Überprüfe deine Eingabe und versuch es nochmal!")

        while True:
            try:
                m = int(input("Gib dein Gewicht in KG an!\n"))
                break
            except ValueError:
                print("FEHLER! Gib eine ganze Zahl an!")

        while True:
            try:
                V = int(input("Wie viel hast du heute ca. getrunken in ml?\n"))
                break
            except ValueError:
                print("FEHLER! Gib eine ganze Zahl an!")

        while True:
            getraenk = input("Was hast du heute getrunken?\nBier, Wein oder Scotch?\n").capitalize()

            if getraenk == "Bier":
                e = 0.05
                break
            elif getraenk == "Wein":
                e = 0.12
                break
            elif getraenk == "Scotch":
                e = 0.46
                break
            else:
                print("Dieses Getränk kenne ich nicht! Versuch es noch einmal.")

        ergebnis = promillerechner(r, m, V, e)
        if geschlecht == "Mann":
            print(f"Da du ein {geschlecht} bist, {m}KG wiegst und ca. {V}ml {getraenk} getrunken hast. Ergibt sich der folgende Promille Wert: {ergebnis:.2f}")
        else:
            print(f"Da du eine {geschlecht} bist, {m}KG wiegst und ca. {V}ml {getraenk} getrunken hast. Ergibt sich der folgende Promille Wert: {ergebnis:.2f}")

        break

    else:
        print("FEHLER! Gib 1 oder 2 an!")

# ==============================================================================