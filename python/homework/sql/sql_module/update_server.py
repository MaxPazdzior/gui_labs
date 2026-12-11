# ==============================================================================

import sqlite3

# ==============================================================================

db_pfad = "GUI/Python/Hausaufgaben/SQL/server.db"

# Daten bereitstellen (Liste von Dictionaries)
serverdaten = [
    {"Servername": "web01", "IP_Adresse": "192.168.1.10", "Betriebssystem": "Ubuntu", "Status": "online", "Standort": "München"},
    {"Servername": "db01", "IP_Adresse": "192.168.1.50", "Betriebssystem": "Debian", "Status": "offline", "Standort": "Berlin"},
    {"Servername": "mail01", "IP_Adresse": "192.168.1.25", "Betriebssystem": "Ubuntu", "Status": "online", "Standort": "Köln"},
    {"Servername": "firew01", "IP_Adresse": "192.168.1.30", "Betriebssystem": "pfSense", "Status": "online", "Standort": "Hamburg"},
]

def update_server():
    erlaubte_spalten = ["Servername", "IP_Adresse", "Betriebssystem", "Status", "Standort"]

    while True:
        gaendeterserver = 0
        servername = input("Welchen Server möchtest du bearbeiten?\n").lower()
        spalte = input(
            "Was möchtest du bearbeiten? Wähle aus:\n"
            "Servername, IP_Adresse, Betriebssystem, Status, Standort\n"
        ).strip()

        if spalte not in erlaubte_spalten:
            print("Ungültige Spalte! Bitte achte genau auf die Schreibweise.\n")
            continue

        neuer_wert = input(f"Neuer Wert für {spalte}:\n").strip()
        if spalte == "Servername":
            neuer_wert = neuer_wert.lower()

        verbindung = None
        try:
            verbindung = sqlite3.connect(db_pfad)

            with verbindung:
                cursor = verbindung.cursor()
                sql = f"UPDATE server SET {spalte} = ? WHERE Servername = ?"
                cursor.execute(sql, (neuer_wert, servername))
                gaendeterserver = cursor.rowcount

        except sqlite3.Error as e:
            print(f"Datenbankfehler: {e}")
            raise SystemExit(100) from e
        except Exception as e:
            print(f"Sonstiger Fehler beim Datenbankzugriff: {e}")
            raise SystemExit(99) from e

        finally:
            if verbindung is not None:
                verbindung.close()

        if gaendeterserver == 0:
            print(f"Der Server '{servername}' wurde nicht gefunden.\n")
        else:
            print(f"Server '{servername}' wurde erfolgreich aktualisiert.")
            break

# ==============================================================================