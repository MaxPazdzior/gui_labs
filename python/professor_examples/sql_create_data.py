# ==============================================================================

import sqlite3

db_pfad = "adressdaten.db"

# Daten bereitstellen (Liste von Dictionaries)
adressdaten = [
    { "Nr": "1", "Vorname": "Marli", "Nachname": "Moor", "Strasse": "Giescheider Weg 82",
      "Mail": "marlimoor@justDezemberl.none", "Datum": "03.08.2017"
    },
    { "Nr": "2", "Vorname": "Joschka", "Nachname": "Klingel", "Strasse": "Diedenberg 13",
      "Mail": "joschka15@xyz.none", "Datum": "17.12.2014"
    },
]

verbindung = None

# SQLite-Datenbank beschreiben
try:
    verbindung = sqlite3.connect(db_pfad)

    with verbindung:
        cursor = verbindung.cursor()

        # Tabelle erstellen
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS adressen (
                Nr TEXT PRIMARY KEY,
                Vorname TEXT,
                Nachname TEXT,
                Strasse TEXT,
                Mail TEXT,
                Datum TEXT
            )
        """)

        # Daten einfügen (überschreibt bestehende Einträge mit gleicher Nr via INSERT OR REPLACE)
        for eintrag in adressdaten:
            cursor.execute(
                """
                INSERT OR REPLACE INTO adressen (Nr, Vorname, Nachname, Strasse, Mail, Datum)
                VALUES (:Nr, :Vorname, :Nachname, :Strasse, :Mail, :Datum)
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