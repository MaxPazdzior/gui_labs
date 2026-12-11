# ==============================================================================

# Dozenten Lösung

# import json

# def json_einlesen(dateipfad):
#     try:
#         with open(dateipfad, "r", encoding="utf-8") as d_json:
#             daten = json.load(d_json)
#     except FileNotFoundError as e:
#         raise FileNotFoundError(f"Datei '{dateipfad}' wurde nicht gefunden.") from e
#     except json.JSONDecodeError as e:
#         raise ValueError(f"Die JSON-Datei '{dateipfad}' enthält ungültiges JSON.") from e
#     except OSError as e:
#         raise OSError(f"Zugriffsfehler auf die JSON-Datei '{dateipfad}': {e}") from e

#     # if isinstance(server_daten, list):
#     #     for server in server_daten:
#     #         print(server)
#     # else:
#     #     print("Erwartet wurde eine JSON-Liste, erhalten wurde:", type(server_daten).__name__)
#     return daten

# def berechne_blutalkoholkonzentration(volumen, alkohol_volumen_anteil, verteilungsfaktor, masse):
#     """
#     Mit der Widmark-Formel lässt sich die Blutalkoholkonzentration abschätzen:
#     𝑐 = A / (m * r) mit 𝐴 = 𝑉 ∗ 𝜀 ∗ 𝜌
#     wobei
#     c: Alkoholkonzentration im Blut in [g/kg]
#     A: aufgenommene Masse des Alkohols in [g]
#     r: Verteilungsfaktor im Körper – Männer: 𝑟 ≈0,7 - Frauen: 𝑟 ≈0,6
#     m: Masse der Person in [kg]
#     V: Volumen des Getränks in [ml]
#     𝜀: Alkoholvolumenanteil in [%], z.B. 𝐵𝑖𝑒𝑟 ≈ 0,05 %
#     𝜌: Dichte von Alkohol [g/ml] 𝜌 = 0,8 ௚
#     :param volumen:
#     :param alkohol_volumen_anteil:
#     :param verteilungsfaktor:
#     :param masse:
#     :return: alkohol_konzentration
#     """
#     dichte_alkohol = 0.8
#     masse_Alkohol = volumen * alkohol_volumen_anteil * dichte_alkohol
#     alkohol_konzentration = masse_Alkohol / (masse * verteilungsfaktor)
#     return alkohol_konzentration

# dateipfad_parameter = "widmark_parameter.json"
# widmark_parameter = json_einlesen(dateipfad_parameter)

# dateipfad_testdaten = "widmark_testdaten.json"
# testdaten = json_einlesen(dateipfad_testdaten)

# for testwert in testdaten:
#     volumen = testwert["volumen_ml"]
#     alkohol_vol = widmark_parameter["epsilon_werte"][testwert["getraenk"]]
#     verteilungsfaktor = widmark_parameter["verteilungsfaktor_r"][testwert["geschlecht"]]
#     masse = testwert["masse_kg"]
#     c = berechne_blutalkoholkonzentration(volumen, alkohol_vol, verteilungsfaktor, masse)
#     print(f"ID {testwert['id']}: {c:.3f} Promille")

# print(f"Es wurde {len(testdaten)} Testdaten berechnet.")

# ==============================================================================