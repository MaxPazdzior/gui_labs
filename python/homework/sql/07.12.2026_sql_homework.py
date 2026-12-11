# ==============================================================================

# Server-Verwaltung

# Entwickeln Sie ein Python-Programm, das eine kleine Serververwaltung implementiert.
# Die Serverdaten sollen in einer SQL-DB gespeichert und von dort auch wieder eingelesen werden können.
# Für Server sollen folgende Werte gespeichert werden können:

# Servername, IP-Adresse, Betriebssystem, Status und Standort

# mit Werten, wie zum Beispiel:
# web01, 192.168.1.10,, Ubuntu, online, München
# db01, 192.168.1.50, Debian, offline, Berlin
# mail01, 192.168.1.25, Ubuntu, online, Köln
# firew01, 192.168.1.30, pfSense, online, Hamburg

# Implementieren Sie folgende Funktionen:

# a. create_server()
# Nimmt vom Benutzer Servername, ip-Adresse, Betriebssystem und Standortentgegen und erzeugt einen
# neuen Eintrag in der Tabelle

# b. list_server()
# Liest alle server aus der Tabelle und zeigt sie übersichtlich an.

# c. find_server_by_name()
# Gibt zu einem eingegebenen Namen den passenden Server zurück.

# d. delete_server()
# Löscht einen Server

# e. update_server()
# Bearbeitet die Daten eines bestehenden Servers

# ==============================================================================

import sqlite3

# ==============================================================================

# Hier wird die Datenbank aufgesetzt

# ==============================================================================

db_pfad = "GUI/Python/Hausaufgaben/server.db"

# Daten bereitstellen (Liste von Dictionaries)
serverdaten = [
    {"Servername": "web01", "IP_Adresse": "192.168.1.10", "Betriebssystem": "Ubuntu", "Status": "online", "Standort": "München"},
    {"Servername": "db01", "IP_Adresse": "192.168.1.50", "Betriebssystem": "Debian", "Status": "offline", "Standort": "Berlin"},
    {"Servername": "mail01", "IP_Adresse": "192.168.1.25", "Betriebssystem": "Ubuntu", "Status": "online", "Standort": "Köln"},
    {"Servername": "firew01", "IP_Adresse": "192.168.1.30", "Betriebssystem": "pfSense", "Status": "online", "Standort": "Hamburg"},
]

verbindung = None

# SQLite-Datenbank beschreiben
try:
    verbindung = sqlite3.connect(db_pfad)

    with verbindung:
        cursor = verbindung.cursor()

        # Tabelle erstellen
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS server (
                Servername TEXT PRIMARY KEY,
                IP_Adresse TEXT,
                Betriebssystem TEXT,
                Status TEXT,
                Standort TEXT
            )
        """)

        # Daten einfügen (überschreibt bestehende Einträge mit gleicher Nr via INSERT OR REPLACE)
        for eintrag in serverdaten:
            cursor.execute(
                """
                INSERT OR REPLACE INTO server (Servername, IP_Adresse, Betriebssystem, Status, Standort)
                VALUES (:Servername, :IP_Adresse, :Betriebssystem, :Status, :Standort)
                """,
                eintrag,
            )

    print("Daten erfolgreich in die SQLite-Datenbank geschrieben.")

except sqlite3.Error as e:
    raise RuntimeError(f"Datenbankfehler: {e}") from e

finally:
    if verbindung is not None:
        verbindung.close()

# ==============================================================================

# Hier wird die Datenbank per Python geöffnet und abgefragt

# ==============================================================================

db_pfad = "GUI/Python/Hausaufgaben/server.db"
verbindung = None
serverdaten_sqlite = []

# SQLite-Datenbank auslesen
try:
    verbindung = sqlite3.connect(db_pfad)
    cursor = verbindung.cursor()
    cursor.execute("SELECT * FROM server")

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

# -------------------------------------------------------------
# Verarbeitung (bleibt komplett identisch)
# -------------------------------------------------------------

# Die Elemente der Liste nacheinander ausgeben
print("\n--- Eingelesene Datensätze ---")
for daten in serverdaten_sqlite:
    for k in daten.keys():
        print(f"{k:15}: {daten[k]}")
    print("-" * 40)

# ==============================================================================

# Ab hier fangen die Aufgaben an

# ==============================================================================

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

def list_server():
    verbindung = None
    serverdaten_sqlite = []

    try:
        verbindung = sqlite3.connect(db_pfad)
        cursor = verbindung.cursor()
        cursor.execute("SELECT * FROM server")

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

    print("\n--- Eingelesene Datensätze ---")
    for daten in serverdaten_sqlite:
        for k in daten.keys():
            print(f"{k:15}: {daten[k]}")
        print("-" * 40)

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

while True:
    print("\n--- Serververwaltung ---")
    print("1: Neuen Server anlegen (create_server)")
    print("2: Alle Server anzeigen (list_server)")
    print("3: Server nach Name suchen (find_server_by_name)")
    print("4: Server löschen (delete_server)")
    print("5: Server bearbeiten (update_server)")
    print("0: Beenden")

    wahl = input("Bitte wähle eine Option: ").strip()

    if wahl == "1":
        create_server()
    elif wahl == "2":
        list_server()
    elif wahl == "3":
        find_server_by_name()
    elif wahl == "4":
        delete_server()
    elif wahl == "5":
        update_server()
    elif wahl == "0":
        print("Programm beendet.")
        break
    else:
        print("Ungültige Eingabe, bitte 0 bis 5 wählen.")

# ==============================================================================