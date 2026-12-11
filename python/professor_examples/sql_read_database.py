# ==============================================================================

import sqlite3

db_pfad = "adressdaten.db"
verbindung = None
adressdaten_sqlite = []

# SQLite-Datenbank auslesen
try:
    verbindung = sqlite3.connect(db_pfad)
    cursor = verbindung.cursor()
    cursor.execute("SELECT * FROM adressen")

    spaltennamen = [beschreibung[0] for beschreibung in cursor.description]

    for zeile in cursor.fetchall():
        eintrag_dict = {spalte: zeile[idx] for idx, spalte in enumerate(spaltennamen)}
        adressdaten_sqlite.append(eintrag_dict)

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
for adresse in adressdaten_sqlite:
    for k in adresse.keys():
        print(f"{k:15}: {adresse[k]}")
    print("-" * 40)

# ==============================================================================