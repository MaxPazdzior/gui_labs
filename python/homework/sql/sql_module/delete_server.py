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

def delete_server():
    while True:
        gelöschte_server = 0
        userdel = input("Welchen Server willst du löschen\n").lower()

        verbindung = None

        try:
            verbindung = sqlite3.connect(db_pfad)

            with verbindung:
                cursor = verbindung.cursor()
                cursor.execute("DELETE FROM server WHERE Servername = ?", (userdel,))

            gelöschte_server = cursor.rowcount
        except sqlite3.Error as e:
            print(f"Datenbankfehler: {e}")
            raise SystemExit(100) from e
        except Exception as e:
            print(f"Sonstiger Fehler beim Datenbankzugriff: {e}")
            raise SystemExit(99) from e

        finally:
            if verbindung is not None:
                verbindung.close()

        if gelöschte_server == 0:
            print(f"Der Server {userdel} existiert nicht")
        else:
            print(f"Der Server {userdel} wurde erfolgreich gelöscht")
            break

# ==============================================================================