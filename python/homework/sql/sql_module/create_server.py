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


def create_server():

    userserver = input("Wie soll dein Server heißen?\n").lower()
    userip = input("Wie ist deine IP Adresse?\n")
    usersystem = input("Auf welchem Betriebssystem bist du?\n")
    userstatus = input("Soll der Server offline oder online sein?\n")
    usersstandort = input("Woher steht der Server?\n")

    userdaten = {
        "Servername": userserver,
        "IP_Adresse": userip,
        "Betriebssystem": usersystem,
        "Status": userstatus,
        "Standort": usersstandort
    }

    verbindung = None

    try:
        verbindung = sqlite3.connect(db_pfad)

        with verbindung:
            cursor = verbindung.cursor()

            cursor.execute(
            """
            INSERT INTO server (Servername, IP_Adresse, Betriebssystem, Status, Standort)
            VALUES (:Servername, :IP_Adresse, :Betriebssystem, :Status, :Standort)
            """,
                userdaten,
            )

        print("Daten erfolgreich in die SQLite-Datenbank geschrieben.")

    except sqlite3.Error as e:
        raise RuntimeError(f"Datenbankfehler: {e}") from e

    finally:
        if verbindung is not None:
            verbindung.close()

# ==============================================================================