# ==============================================================================

import sqlite3

db_pfad = "adressdaten.db"

# Daten bereitstellen (Liste von Dictionaries)
adressdaten = [
    { "Nr": "3", "Vorname": "Egidius", "Nachname": "Springmann", "Strasse": "Karl-Str 99",
      "Mail": "es.1991@domain.none", "Datum": "13.12.1995"
    }
]

verbindung = None

# SQLite-Datenbank beschreiben
try:
    verbindung = sqlite3.connect(db_pfad)

    with verbindung:
        cursor = verbindung.cursor()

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