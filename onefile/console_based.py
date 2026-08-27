Namen = []
Reihenfolge = []
Spielübersicht = []
Spielstand = []
Spielpunkte = []
# Name Spiel
Spielbezeichnung  = input("Geben Sie den Namen des Spiels ein: ")
# Abfrage Anzahl Spieler
Anzahl_Spieler  = int(input("Geben Sie die Anzahl der Spieler ein: "))
# Abfrage Namen
print("Geben Sie die Namen der Spieler ein")
for i in range(Anzahl_Spieler):
    Eingabe = input(f"Spieler {i+1}: ")
    Namen.append(Eingabe)
    Reihenfolge.append(Eingabe)
    Spielstand.append(int(0))
for y in range(10): 
    # Angabe Geben, Hören, Sagen
    print("Geben: ", Reihenfolge[0])
    print("Hören: ", Reihenfolge[1])
    print("Sagen: ", Reihenfolge[2])
    Reihenfolge.append(Reihenfolge.pop(0))
    # Spieleingabe
    Name_Spiel  = input("Welcher Spieler hat gespielt? ")
    Ausgang_Spiel  = input("Wie ist das Spiel ausgegangen? ")
    Wert_Spiel  = input("Wie viele Punkte gibt das Spiel? ")
    # Spielübersicht
    Spielübersicht.append(Spielstand)
    Spielpunkte.clear()
    for i in range(Anzahl_Spieler):
        if i == Namen.index(Name_Spiel):
            Spielpunkte.append(int(Wert_Spiel))
        else:
            Spielpunkte.append(int(0))
    if Ausgang_Spiel == "Sieg":
        Spielstand = [element1 + element2 for (element1, element2) in zip(Spielstand, Spielpunkte)]
    else:
        Spielpunkte = [z * 2 for z in Spielpunkte]
        Spielstand = [element1 -  element2 for (element1, element2) in zip(Spielstand, Spielpunkte)]
    for i in range(len(Namen)):
        print(f"{Namen[i]:>10}", end = "")
    print()
    for i in range(len(Spielübersicht)):
        for x in range(len(Namen)):
            print(f"{Spielübersicht[i][x]:>10}", end = "")
        print() 
    for i in range(len(Namen)):
        print(f"{Spielstand[i]:>10}", end = "")
    print()