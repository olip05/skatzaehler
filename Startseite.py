import tkinter as tk
import csv
from datetime import datetime

name ="TEST"
players = ['papa', 'oli', 'pat', 'oms', 'mama']
order = ['oms', 'mama', 'papa', 'oli', 'pat']
summary = []
actual = [" ", 0, 0, 0, 0, 0]
points = []
Prognose = "Test"

def on_closing():
    date = datetime.now().strftime("%y-%m-%d %H-%M")
    filename = f"{date} {name}"
    summary.append(actual)

    with open(f"saved_games\{filename}.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(players)
        writer.writerow(order)
        writer.writerows(summary)

    print(f"Die Datei {filename} wurde erfolgreich erstellt.")

    window.destroy()

def draw_new_game():
    def destroy_widgets_in_frame(frame):
        for widget in frame.winfo_children():
            widget.destroy()
    
    destroy_widgets_in_frame(frame_summary)
    destroy_widgets_in_frame(frame_actual)
    destroy_widgets_in_frame(frame_geben)

    canvas_summary.yview_scroll(number = 10, what= 'units')

    label_geben = tk.Label(frame_geben, text= "Geben")
    label_geben.grid(row=0, column = players.index(order[0]) + 1)

    label_hören = tk.Label(frame_geben, text= "Hören")
    label_hören.grid(row=0, column = players.index(order[1]) + 1)

    label_sagen = tk.Label(frame_geben, text= "Sagen")
    label_sagen.grid(row=0, column = players.index(order[2]) + 1)

    for player in range(len(players) +1):
        label = tk.Label(frame_actual, anchor = "center", text = f"{actual[player]}", font = ('calibri',10), relief = "solid", borderwidth = 2)
        label.grid(row = 0, column = player, sticky = "nsew")

    for game in range(len(summary)):
        for player in range(len(players) + 1):
            label = tk.Label(frame_summary, anchor= "center", text = f"{summary[game][player]}", font=('calibri',10), relief = "solid", borderwidth = 2)
            label.grid(row = game + 1, column = player, sticky = "nsew")
            if game > 0 and player > 0:
                if summary[game][player] > summary[game - 1][player]:
                    label.configure(bg= "green")
                elif summary[game][player] < summary[game - 1][player]:
                    label.configure(bg= "red")

def calculate_game():
    global actual
    spiel = ["Schell", "Rot", "Grün", "Eichel", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, "Grand"]
    spielwert = 0
    farbwert = var_spiel.get()
    if farbwert == 0:
        farbwert = 12
    name_game = spiel[farbwert - 9]
    player = players[var_player.get()]
    if var_sieg.get() == 0:
        spielausgang = "Sieg"
    else:
        spielausgang = "Niederlage"
    bubenwert = var_buben.get()

    ouvert = var_ouvert.get()
    hand = var_hand.get()
    schneider = var_schneider.get()
    schneider_angesagt = var_schneider_angesagt.get()
    schwarz = var_schwarz.get()
    schwarz_angesagt = var_schwarz_angesagt.get()
    kontra = var_kontra.get()
    re = var_re.get()
    
    if bubenwert != 0 and ouvert:
        bubenwert +=6
        name_game = name_game  + " Ouvert"
    
    if bubenwert != 0 and not(ouvert) and hand:
        bubenwert +=1
        name_game = name_game + " Hand"

    if bubenwert != 0 and not(ouvert) and schneider:
        bubenwert +=1
        name_game = name_game + " Schneider"

    if bubenwert != 0 and not(ouvert) and schneider and schneider_angesagt:
        bubenwert +=1
        name_game = name_game + " Angesagt"

    if bubenwert != 0 and not(ouvert) and schwarz:
        bubenwert +=1
        name_game = name_game + " Schwarz"

    if bubenwert != 0 and not(ouvert) and schwarz and schwarz_angesagt:
        bubenwert +=1
        name_game = name_game + " Angesagt"

    spielwert = bubenwert * farbwert
    name_game = f"{bubenwert}x {name_game}"

    if bubenwert == 0 and not(hand) and not(ouvert):
        spielwert = 23
        name_game = "Null"
    elif bubenwert == 0 and hand and not(ouvert):
        spielwert = 35
        name_game = "Null Hand"
    elif bubenwert == 0 and not(hand) and ouvert:
        spielwert = 46
        name_game = "Null Ouvert"        
    elif bubenwert == 0 and hand and ouvert:
        spielwert = 59
        name_game = "Null Ouvert Hand"  

    if kontra and not(re):
        spielwert *= 2
    elif kontra and re:
        spielwert *= 4

    if spielausgang == "Niederlage" and not(hand) and not(ouvert):
        spielwert *= -2
    elif spielausgang == "Niederlage" and (hand or ouvert):
        spielwert *= -1

    if spielausgang == "Sieg":
        label_rechnung.configure(text = f"{player} gewinnt {spielwert} Punkte")
    elif spielausgang == "Niederlage":
        label_rechnung.configure(text = f"{player} verliert {spielwert *-1} Punkte")

def show_menu():
    pass

def add_new_game():
    global actual
    spiel = ["Schell", "Rot", "Grün", "Eichel", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, "Grand"]
    spielwert = 0
    farbwert = var_spiel.get()
    if farbwert == 0:
        farbwert = 12
    name_game = spiel[farbwert - 9]
    player = players[var_player.get()]
    if var_sieg.get() == 0:
        spielausgang = "Sieg"
    else:
        spielausgang = "Niederlage"
    bubenwert = var_buben.get()

    ouvert = var_ouvert.get()
    hand = var_hand.get()
    schneider = var_schneider.get()
    schneider_angesagt = var_schneider_angesagt.get()
    schwarz = var_schwarz.get()
    schwarz_angesagt = var_schwarz_angesagt.get()
    kontra = var_kontra.get()
    re = var_re.get()
    
    if bubenwert != 0 and ouvert:
        bubenwert +=6
        name_game = name_game  + " Ouvert"
    
    if bubenwert != 0 and not(ouvert) and hand:
        bubenwert +=1
        name_game = name_game + " Hand"

    if bubenwert != 0 and not(ouvert) and schneider:
        bubenwert +=1
        name_game = name_game + " Schneider"

    if bubenwert != 0 and not(ouvert) and schneider and schneider_angesagt:
        bubenwert +=1
        name_game = name_game + " Angesagt"

    if bubenwert != 0 and not(ouvert) and schwarz:
        bubenwert +=1
        name_game = name_game + " Schwarz"

    if bubenwert != 0 and not(ouvert) and schwarz and schwarz_angesagt:
        bubenwert +=1
        name_game = name_game + " Angesagt"

    spielwert = bubenwert * farbwert
    name_game = f"{bubenwert}x {name_game}"

    if bubenwert == 0 and not(hand) and not(ouvert):
        spielwert = 23
        name_game = "Null"
    elif bubenwert == 0 and hand and not(ouvert):
        spielwert = 35
        name_game = "Null Hand"
    elif bubenwert == 0 and not(hand) and ouvert:
        spielwert = 46
        name_game = "Null Ouvert"        
    elif bubenwert == 0 and hand and ouvert:
        spielwert = 59
        name_game = "Null Ouvert Hand"  

    if kontra and not(re):
        spielwert *= 2
    elif kontra and re:
        spielwert *= 4

    if spielausgang == "Niederlage" and not(hand) and not(ouvert):
        spielwert *= -2
    elif spielausgang == "Niederlage" and (hand or ouvert):
        spielwert *= -1

    order.append(order.pop(0))
    summary.append(actual)
    points.clear()

    points.append("")
    for i in range(len(players)):
        if i == players.index(player):
            points.append(int(spielwert))
        else:
            points.append(int(0))
    
    actual = [element1 + element2 for (element1, element2) in zip(actual, points) if actual.index(element1) > 0]
    actual.insert(0, f"{name_game}")

    draw_new_game()

def delete_last_game():
    if len(summary) >= 1:
        global actual
        order.insert(0, order.pop(-1))
        actual = summary[-1]
        summary.pop(-1)

        draw_new_game()

def check_status():
    ouvert = var_ouvert.get()
    kontra = var_kontra.get()
    re = var_re.get()
    bubenwert = var_buben.get()

    if bubenwert == 0:
        for checkbutton in [checkbutton_schneider, checkbutton_schneider_angesagt, checkbutton_schwarz, checkbutton_schwarz_angesagt, radiobutton_Eichel, radiobutton_Grün, radiobutton_Rot, radiobutton_Schell, radiobutton_Grand]:
            checkbutton.configure(state= "disabled")
            checkbutton.deselect()
        var_spiel.set(0)           
        checkbutton_hand.configure(state = "normal")
    else: 
        for checkbutton in [checkbutton_schneider, checkbutton_schneider_angesagt, checkbutton_schwarz, checkbutton_schwarz_angesagt, radiobutton_Eichel, radiobutton_Grün, radiobutton_Rot, radiobutton_Schell, radiobutton_Grand]:
            checkbutton.configure(state= "normal")
    
    if bubenwert != 0 and ouvert:
        for checkbutton in [checkbutton_schneider, checkbutton_schneider_angesagt, checkbutton_schwarz, checkbutton_schwarz_angesagt, checkbutton_hand]:
            checkbutton.deselect() 
            checkbutton.configure(state= "disabled")
    elif bubenwert != 0 and not(ouvert): 
        for checkbutton in [checkbutton_schneider, checkbutton_schneider_angesagt, checkbutton_schwarz, checkbutton_schwarz_angesagt, checkbutton_hand]:
            checkbutton.configure(state= "normal")
    
    if re and not kontra:
        var_kontra.set(True)

    calculate_game()

def check_schneider_schwarz():
    bubenwert = var_buben.get()
    schneider = var_schneider.get()
    schneider_angesagt = var_schneider_angesagt.get()
    schwarz = var_schwarz.get()
    schwarz_angesagt = var_schwarz_angesagt.get()
    if bubenwert != 0:
        if schwarz_angesagt:
            var_schneider.set(True)
            var_schneider_angesagt.set(True)
            var_schwarz.set(True)
        elif schwarz:
            var_schneider.set(True)
            var_schneider_angesagt.set(True)
        elif schneider_angesagt:
            var_schneider.set(True)
    
    calculate_game()

window = tk.Tk()
window.title("Skatzähler")
window.geometry("450x800")
#window.resizable(False, False)

window.rowconfigure(0, minsize=40)
window.rowconfigure(1, minsize=760)

window.columnconfigure(0, minsize=450)

var_sieg = tk.IntVar()
var_player = tk.IntVar()
var_spiel = tk.IntVar()
var_spiel.set(0)
var_buben = tk.IntVar()
var_schneider = tk.BooleanVar()
var_schneider_angesagt = tk.BooleanVar()
var_schwarz = tk.BooleanVar()
var_schwarz_angesagt = tk.BooleanVar()
var_ouvert = tk.BooleanVar()
var_hand = tk.BooleanVar()
var_kontra = tk.BooleanVar()
var_re = tk.BooleanVar()


bild_menu = tk.PhotoImage(file="Menu.png")
button_menu = tk.Button(window, image= bild_menu, command = "show_menu", borderwidth=0)
button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "nw")

mainframe = tk.Frame(window)
mainframe.grid(row = 1, column = 0)

mainframe.rowconfigure(0, minsize=32)
mainframe.rowconfigure(1, minsize=25)
mainframe.rowconfigure(2, minsize=402)
mainframe.rowconfigure(3, minsize=25)
mainframe.rowconfigure(4, minsize=25)
mainframe.rowconfigure(5, minsize=256)

mainframe.columnconfigure(0, minsize=450)

label_name = tk.Label(mainframe, anchor= "center", text = f"{name}", font=('calibri', 15), highlightbackground = "black", highlightthickness = 2)
label_name.grid(row=0, column=0, padx = 2, pady = 0, sticky = "nsew", columnspan= 2)

frame_player_names = tk.Frame(mainframe, highlightbackground = "black", highlightthickness = 2)
frame_player_names.grid(row = 1, column = 0,  padx = 2, pady = 0, sticky= "nsew")

for i in range(len(players) + 1):
    frame_player_names.columnconfigure(i, weight = 1)

for i in range(len(players)):
    label = tk.Label(frame_player_names, anchor= "center", text = f"{players[i]}", font=('calibri',10), relief = "solid", borderwidth = 2)
    label.grid(row = 0, column = i + 1, sticky = "nsew")

def on_canvas_configure(event):
    canvas_summary.configure(scrollregion=canvas_summary.bbox("all"))
    canvas_summary.yview_scroll(number = 10, what= 'units')

canvas_summary = tk.Canvas(mainframe)
canvas_summary.grid(row = 2, column = 0, sticky = "nsew")

scrollbar_summary = tk.Scrollbar(mainframe, command=canvas_summary.yview)
scrollbar_summary.grid(row = 1, column = 1, sticky = "ns", rowspan = 4)
canvas_summary.configure(yscrollcommand=scrollbar_summary.set)

frame_summary = tk.Frame(canvas_summary)
canvas_summary.create_window((0, 0), window=frame_summary, anchor="nw", width = 450)

frame_summary.bind("<Configure>", on_canvas_configure)

for i in range(len(players) + 1):
    frame_summary.columnconfigure(i, weight = 1)
frame_summary.columnconfigure(len(players) + 2, weight = 0)

for game in range(len(summary)):
     for player in range(len(players) + 1):
        label = tk.Label(frame_summary, anchor= "center", text = f"{summary[game][player]}", font=('calibri',10), relief = "solid", borderwidth = 2)
        label.grid(row = game + 1, column = player, sticky = "nsew")
frame_summary.update_idletasks()
canvas_summary.config(scrollregion=canvas_summary.bbox("all"))

frame_actual = tk.Frame(mainframe, highlightbackground = "black", highlightthickness = 2)
frame_actual.grid(row=3, column=0, padx = 2, pady = 0, sticky = "nsew")
for i in range(len(players) + 1):
    frame_actual.columnconfigure(i, weight = 1)
for player in range(len(players) +1):
    label = tk.Label(frame_actual, anchor = "center", text = f"{actual[player]}", font = ('calibri',10), relief = "solid", borderwidth = 2)
    label.grid(row = 0, column = player, sticky = "nsew")

frame_input = tk.Frame(mainframe, highlightbackground = "black", highlightthickness = 2)
frame_input.grid(row=5, column=0, padx = 2, pady = 2, sticky = "nsew", columnspan= 2)
for i in range(6):
    frame_input.columnconfigure(i, weight = 1)

# create radiobuttons for Sieg and Niederlage
label_ausgang = tk.Label(frame_input, text = "Spielausgang")
label_ausgang.grid(row = 5, column = 0, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Sieg = tk.Radiobutton(frame_input, text = "Sieg", variable = var_sieg, value = 0, indicatoron= 0, command = calculate_game)
radiobutton_Sieg.grid(row = 5, column = 2, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Niederlage = tk.Radiobutton(frame_input, text = "Niederlage", variable = var_sieg, value = 1, indicatoron= 0, command = calculate_game)
radiobutton_Niederlage.grid(row = 5, column = 3, sticky = "nsew", padx= 1, pady= 1)

# Spielerauswahl Radiobuttons
label_einzelspieler = tk.Label(frame_input, text = "Einzelspieler")
label_einzelspieler.grid(row = 0, column = 0, sticky = "nsew", padx= 1, pady= 1)

radiobutton_player1 = tk.Radiobutton(frame_input, text = f"{players[0]}", variable = var_player, value = 0, indicatoron= 0, command = calculate_game)
radiobutton_player1.grid(row = 0, column = 1, sticky = "nsew", padx= 1, pady= 1)

radiobutton_player2 = tk.Radiobutton(frame_input, text = f"{players[1]}", variable = var_player, value = 1, indicatoron= 0, command = calculate_game)
radiobutton_player2.grid(row = 0, column = 2, sticky = "nsew", padx= 1, pady= 1)

radiobutton_player3 = tk.Radiobutton(frame_input, text = f"{players[2]}", variable = var_player, value = 2, indicatoron= 0, command = calculate_game)
radiobutton_player3.grid(row = 0, column = 3, sticky = "nsew", padx= 1, pady= 1)
 
if len(players) >= 4:
    radiobutton_player4 = tk.Radiobutton(frame_input, text = f"{players[3]}", variable = var_player, value = 3, indicatoron= 0, command = calculate_game)
    radiobutton_player4.grid(row = 0, column = 4, sticky = "nsew", padx= 1, pady= 1)
if len(players) == 5:
    radiobutton_player5 = tk.Radiobutton(frame_input, text = f"{players[4]}", variable = var_player, value = 4, indicatoron= 0, command = calculate_game)
    radiobutton_player5.grid(row = 0, column = 5, sticky = "nsew", padx= 1, pady= 1)

# Wertigkeit
label_buben = tk.Label(frame_input, text = "mit/ohne")
label_buben.grid(row = 1, column = 0, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Null = tk.Radiobutton(frame_input, text = 'Null',  variable = var_buben, value = 0, indicatoron= 0, command= check_status)
radiobutton_Null.grid(row = 1, column = 1, sticky = "nsew", padx= 1, pady= 1)

radiobutton_1 = tk.Radiobutton(frame_input, text = "1", variable = var_buben, value = 2, indicatoron= 0, command= check_status)
radiobutton_1.grid(row = 1, column = 2, sticky = "nsew", padx= 1, pady= 1)

radiobutton_2 = tk.Radiobutton(frame_input, text = "2", variable = var_buben, value = 3, indicatoron= 0, command= check_status)
radiobutton_2.grid(row = 1, column = 3, sticky = "nsew", padx= 1, pady= 1)

radiobutton_3 = tk.Radiobutton(frame_input, text = "3", variable = var_buben, value = 4, indicatoron= 0, command= check_status)
radiobutton_3.grid(row = 1, column = 4, sticky = "nsew", padx= 1, pady= 1)

radiobutton_4 = tk.Radiobutton(frame_input, text = "4", variable = var_buben, value = 5, indicatoron= 0, command= check_status)
radiobutton_4.grid(row = 1, column = 5, sticky = "nsew", padx= 1, pady= 1)

checkbutton_schneider = tk.Checkbutton(frame_input, text = "Schneider", variable = var_schneider, indicatoron= 0, command= check_schneider_schwarz)
checkbutton_schneider.grid(row = 4, column = 1, sticky = "nsew", padx= 1, pady= 1)

checkbutton_schneider_angesagt = tk.Checkbutton(frame_input, text = "Angesagt", variable = var_schneider_angesagt, indicatoron= 0, command= check_schneider_schwarz)
checkbutton_schneider_angesagt.grid(row = 4, column = 2, sticky = "nsew", padx= 1, pady= 1)

checkbutton_schwarz = tk.Checkbutton(frame_input, text = "Schwarz", variable = var_schwarz, indicatoron= 0, command= check_schneider_schwarz)
checkbutton_schwarz.grid(row =4, column = 3, sticky = "nsew", padx= 1, pady= 1)

checkbutton_schwarz_angesagt = tk.Checkbutton(frame_input, text = "Angesagt", variable = var_schwarz_angesagt, indicatoron= 0, command= check_schneider_schwarz)
checkbutton_schwarz_angesagt.grid(row = 4, column = 4, sticky = "nsew", padx= 1, pady= 1)

checkbutton_hand = tk.Checkbutton(frame_input, text = "Hand", variable = var_hand, indicatoron= 0, command= check_status)
checkbutton_hand.grid(row = 3, column = 3, sticky = "nsew", padx= 1, pady= 1)

checkbutton_ouvert = tk.Checkbutton(frame_input, text = "Ouvert", variable = var_ouvert, indicatoron= 0, command= check_status)
checkbutton_ouvert.grid(row = 3, column = 2, sticky = "nsew", padx= 1, pady= 1)

checkbutton_kontra = tk.Checkbutton(frame_input, text = "Kontra", variable = var_kontra, indicatoron= 0, command= check_status)
checkbutton_kontra.grid(row = 6, column = 2, sticky = "nsew", padx= 1, pady= 1)

checkbutton_re = tk.Checkbutton(frame_input, text = "Re", variable = var_re, indicatoron= 0, command= check_status)
checkbutton_re.grid(row = 6, column = 3, sticky = "nsew", padx= 1, pady= 1)

label_rechnung = tk.Label(frame_input, text = "")
label_rechnung.grid(row = 7, column = 1, columnspan = 3, sticky = "nsew", padx= 1, pady= 1)

# Farbe, Grand, Null Radiobuttons
label_farbe = tk.Label(frame_input, text = "Farbe")
label_farbe.grid(row = 2, column = 0, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Eichel = tk.Radiobutton(frame_input, text = "Eichel", variable = var_spiel, value = 0, indicatoron= 0, command= check_status)
radiobutton_Eichel.grid(row = 2, column = 1, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Rot = tk.Radiobutton(frame_input, text = "Rot",  variable = var_spiel, value = 10, indicatoron= 0, command= check_status)
radiobutton_Rot.grid(row = 2, column = 3, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Grand = tk.Radiobutton(frame_input, text = "Grand",  variable = var_spiel, value = 24, indicatoron= 0, command= check_status)
radiobutton_Grand.grid(row = 2, column = 5, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Grün = tk.Radiobutton(frame_input, text = 'Grün',  variable = var_spiel, value = 11, indicatoron= 0, command= check_status)
radiobutton_Grün.grid(row = 2, column = 2, sticky = "nsew", padx= 1, pady= 1)

radiobutton_Schell = tk.Radiobutton(frame_input, text = 'Schell',  variable = var_spiel, value = 9, indicatoron= 0, command= check_status)
radiobutton_Schell.grid(row = 2, column = 4, sticky = "nsew", padx= 1, pady= 1)

# Hinzufügen Button
button_hinzufügen = tk.Button(frame_input, text = "Hinzufügen", command = add_new_game)
button_hinzufügen.grid(row = 7, column = 4, sticky = "nsew", padx= 1, pady= 1)

button_löschen = tk.Button(frame_input, text = "Löschen", command = delete_last_game)
button_löschen.grid(row = 7, column = 5, sticky = "nsew", padx= 1, pady= 1)

frame_geben = tk.Frame(mainframe, highlightbackground = "black", highlightthickness = 2)
frame_geben.grid(row=4, column=0, padx = 2, pady = 0, sticky = "nsew")
for i in range(len(players) + 1):
    frame_geben.columnconfigure(i, weight = 1)

label_geben = tk.Label(frame_geben, text= "Geben")
label_geben.grid(row=0, column = players.index(order[0]) + 1)

label_hören = tk.Label(frame_geben, text= "Hören")
label_hören.grid(row=0, column = players.index(order[1]) + 1)

label_sagen = tk.Label(frame_geben, text= "Sagen")
label_sagen.grid(row=0, column = players.index(order[2]) + 1)

check_status()

window.protocol("WM_DELETE_WINDOW", on_closing)

window.mainloop()