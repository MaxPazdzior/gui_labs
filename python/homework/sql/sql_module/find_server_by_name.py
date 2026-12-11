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

def find_server_by_name():
    while True:
        userfrage = input("Über welchen Server möchtest du Informationen haben?\n").lower()

        verbindung = None
        serverdaten_sqlite = []

        try:
            verbindung = sqlite3.connect(db_pfad)
            cursor = verbindung.cursor()
            cursor.execute("SELECT * FROM server WHERE Servername = ?", (userfrage,))
            spaltennamen = [beschreibung[0] for beschreibung in cursor.description]

            for zeile in cursor.fetchall():
                eintrag_dict = {spalte: zeile[idx] for idx, spalte in enumerate(spaltennamen)}
                serverdaten_sqlite.append(eintrag_dict)

        except sqlite3.Error as e:
            print(f"Datenbankfehler: {e}")
            raise SystemExit(100) from e
        except Exception as e:
            print(f"Sonstiger Fehler beim Datenbankzugriff: {e}")
            raise SystemExit(99) from e

        finally:
            if verbindung is not None:
                verbindung.close()

        if not serverdaten_sqlite:
            print(f"Der Server {userfrage} existiert nicht")
        else:
            print(serverdaten_sqlite)
            break

# ==============================================================================