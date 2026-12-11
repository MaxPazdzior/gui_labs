# ==============================================================================
from sql_module import create_server
from sql_module import list_server
from sql_module import find_server_by_name
from sql_module import delete_server
from sql_module import update_server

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