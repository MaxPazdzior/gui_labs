# ==============================================================================

# Aufgabe 1.
# Weihnachtsbaum
# Von einer Datei soll die Höhe und die Breite eines oder mehrerer Weihnachtsbäume eingelesen werden. 
# Die Weihnachtsbäume sollen in eine Datei ausgegeben werden. 
# Die Anzahl der ausgegebenen Bäume soll auf der Konsole protokolliert werden.

# ==============================================================================

import json

# ==============================================================================

with open("GUI/Python/Weihnachtsbaum.json","r",encoding="utf-8") as datei:
    daten = json.load(datei)

count = 0

for baum in daten:
    if "Weihnachtsbaum" in baum:
        count += 1

print(f"Es wurden {count} Bäume in der json Datei gefunden.")

# ==============================================================================