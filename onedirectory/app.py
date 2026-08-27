import tkinter as tk
import os
import csv
import datetime
from tkinter import messagebox


summary = []
points = []
plays_sum = []
games_sum = []
all_players = []
points_stats = []
games_stats = []
plays_stats = []
plays_won = []
games_won = []
old_filename = ""
old_summary = []
changed = False
loaded = False

def get_all_players_stats():
    all_players.clear()
    games_sum.clear()
    plays_sum.clear()
    points_stats.clear()
    games_stats.clear()
    plays_stats.clear()
    plays_won.clear()
    games_won.clear()
    names = []
    rowes = []
    temp = False
    files = os.listdir("saved_games")
    if len(os.listdir("temporary_files")) > 0:
        files = files + os.listdir("temporary_files")
        temp = True
    for i in files:
        rowes.clear()
        names.clear()
        games_sum.clear()
        plays_sum.clear()
        if files.index(i) == len(files) - 1 and temp == True:
            folder = "temporary_files"
        else: 
            folder = "saved_games"
        print(folder, i)

        with open(os.path.join(folder, i), "r") as f:
            csvreader = csv.reader(f, delimiter= "\n")
            for row in csvreader:
                rowes.append(row)
            names = rowes[0][0].split(",")
            current_points = rowes[-1][0].split(",")[1:]
            summary_stats = []
            help_stats = [row for row in rowes if rowes.index(row) > 1]

            summary_stats.clear()
            for i in range(len(help_stats)):
                index = help_stats[i][0].split(",")[1:]
                index = [int(x) for x in index]
                summary_stats.append(index)

        for name in names:
            player = names.index(name)
            if name not in all_players:
                all_players.append(name[0].upper() + name[1:])
                points_stats.append(int(current_points[player]))
                games_stats.append(1)
                plays_stats.append(len(rowes)-3)
                if player == current_points.index(max(current_points)):
                    games_won.append(1)
                else: 
                    games_won.append(0)
                plays_won.append(0)
                for play in range(len(summary_stats) - 1):
                    if summary_stats[play][player] < summary_stats[play + 1][player]:
                        plays_won[all_players.index(name)] += 1
                print(all_players)
                print(points_stats)
                print(games_stats)
                print(plays_stats)
                print(games_won)
                print(games_sum)
                print(plays_won)
                print(plays_sum)
                print(len(all_players), len(points_stats), len(games_stats), len(plays_stats), len(games_won), len(plays_won))

            else: 
                player_from_all = all_players.index(name)
                print(player_from_all)
                print(points_stats)
                points_stats[player_from_all] += int(current_points[player])
                games_stats[player_from_all] += 1
                plays_stats[player_from_all] += len(rowes)-3
                if player == current_points.index(max(current_points)):
                    games_won[player_from_all] += 1
                for play in range(len(summary_stats) - 1):
                    if summary_stats[play][player] < summary_stats[play + 1][player]:
                        plays_won[player_from_all] += 1
                print(all_players)
                print(points_stats)
                print(games_stats)
                print(plays_stats)
                print(games_won)
                print(plays_won)
                print(len(all_players), len(points_stats), len(games_stats), len(plays_stats), len(games_won), len(plays_won))

        games_sum.append(sum(games_won))
        plays_sum.append(sum(plays_won))
    zipped_list = list(zip(all_players, points_stats, games_stats, games_won, plays_stats, plays_won))
    sorted_list = sorted(zipped_list, key = lambda x: x[1], reverse = True)
    return sorted_list

def delete_old_games():
    print(os.listdir("saved_games"))
    for i in os.listdir("saved_games"):
        date = i.split(' ')[0].split('-')
        print(date)
        dt1 = datetime.date(int(date[0]), int(date[1]), int(date[2]))
        print(dt1)
        print(type(dt1))
        dt2 = datetime.date.today()
        print(dt2)
        print(type(dt2))
        datedelta = dt2 - dt1
        days_difference = datedelta.days
        print(days_difference)
        if days_difference > 90:
            os.remove(os.path.join("saved_games", i))

def destroy_widgets_in_frame(frame):
                for widget in frame.winfo_children():
                    widget.destroy()

def move_temporary_files_to_storage():
    temporary_files = os.listdir("temporary_files")
    
    if len(temporary_files) > 0:
        for i in temporary_files:
            os.replace(f"temporary_files\\{i}", f"saved_games\\{i}")

def show_menu(button_close_menu_state = "normal"):
    def set_equal_column_widths(frames):
        max_widths = {}
        for frame in frames:
            for widget in frame.winfo_children():
                info = widget.grid_info()
                col = info['column']
                width = widget.winfo_reqwidth()
                if col not in max_widths or width > max_widths[col]:
                    max_widths[col] = width
        print(max_widths)
        for frame in frames:
            for col, width in max_widths.items():
                frame.grid_columnconfigure(col, minsize=width)

    def statistik():
        stats = get_all_players_stats()
        def on_canvas_configure(event):
            canvas_statistik.configure(scrollregion=canvas_statistik.bbox("all"))

        print("opened statistik")
        frame_menu.grid_forget()
        label_shader.grid_forget()

        window.rowconfigure(0, minsize=40)
        window.rowconfigure(1, minsize=760)

        window.columnconfigure(0, minsize=450)

        button_menu = tk.Button(window, image= bild_menu, command = show_menu, borderwidth=0)
        button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "w")

        mainframe = tk.Frame(window)
        mainframe.grid(row = 1, column = 0, sticky = "nsew")

        mainframe.rowconfigure(0, minsize= 35)
        mainframe.rowconfigure(1, minsize= 680)
        mainframe.rowconfigure(2, minsize= 35)

        mainframe.columnconfigure(0, minsize= 420)
        mainframe.columnconfigure(1, minsize= 30)

        frame_header = tk.Frame(mainframe)
        frame_header.grid(row = 0, column = 0, sticky = "nsew")

        frame_header.columnconfigure(0, weight = 1)
        frame_header.columnconfigure(1, weight = 1)
        frame_header.columnconfigure(2, weight = 1)
        frame_header.columnconfigure(3, weight = 1)
        frame_header.columnconfigure(4, weight = 1)
        frame_header.columnconfigure(5, weight = 1)

        label = tk.Label(frame_header, anchor= "center", text = "Spieler", font=('calibri',10))
        label.grid(row = 0, column = 0, sticky= "nsew")

        label2 = tk.Label(frame_header, anchor= "center", text = "Punkte", font=('calibri',10))
        label2.grid(row = 0, column = 1, sticky= "nsew")

        label3 = tk.Label(frame_header, anchor= "center", text = "Partien", font=('calibri',10))
        label3.grid(row = 0, column = 2, sticky= "nsew")

        label4 = tk.Label(frame_header, anchor= "center", text = "gewonnen", font=('calibri',10))
        label4.grid(row = 0, column = 3, sticky= "nsew")

        label5 = tk.Label(frame_header, anchor= "center", text = "Spiele", font=('calibri',10))
        label5.grid(row = 0, column = 4, sticky= "nsew")

        label6 = tk.Label(frame_header, anchor= "center", text = "gewonnen", font=('calibri',10))
        label6.grid(row = 0, column = 5, sticky= "nsew")

        canvas_statistik = tk.Canvas(mainframe)
        canvas_statistik.grid(row = 1, column = 0, sticky = "nsew")

        scrollbar_summary = tk.Scrollbar(mainframe, command=canvas_statistik.yview)
        scrollbar_summary.grid(row = 1, column = 1, sticky = "ns")
        canvas_statistik.configure(yscrollcommand=scrollbar_summary.set)

        frame_statistik = tk.Frame(canvas_statistik)
        canvas_statistik.create_window((0, 0), window=frame_statistik, anchor="nw", width = 420)

        frame_statistik.bind("<Configure>", on_canvas_configure)
        canvas_statistik.bind('<Enter>', bound_to_mousewheel)
        canvas_statistik.bind('<Leave>', unbound_to_mousewheel)

        print(len(summary))
        
        frame_statistik.columnconfigure(0, weight = 1)
        frame_statistik.columnconfigure(1, weight = 1)
        frame_statistik.columnconfigure(2, weight = 1)
        frame_statistik.columnconfigure(3, weight = 1)
        frame_statistik.columnconfigure(4, weight = 1)
        frame_statistik.columnconfigure(5, weight = 1)

        for i in range(len(stats)):
            for x in range(6):
                if x == 0:
                    text = stats[i][x]
                    if len(text) > 10:
                        text = text[:7] + "..."

                    label = tk.Label(frame_statistik, anchor= "center", text = text, font=('calibri',10), relief = "solid", borderwidth = 2)
                    label.grid(row = i, column = x, sticky = "nsew")
                elif x == 3 or x == 5:
                    if stats[i][x] > 0:
                        procent = int(round((stats[i][x]*100)/stats[i][x-1], 0))
                    else:
                        procent = 0
                    print(procent)
                    if procent != 0:
                        label = tk.Label(frame_statistik, anchor= "center", text = f"{stats[i][x]} \n {procent}%", font=('calibri',10), relief = "solid", borderwidth = 2)
                        label.grid(row = i, column = x, sticky = "nsew")
                    else:
                        label = tk.Label(frame_statistik, anchor= "center", text = f"{stats[i][x]}", font=('calibri',10), relief = "solid", borderwidth = 2)
                        label.grid(row = i, column = x, sticky = "nsew")
                else:
                    label = tk.Label(frame_statistik, anchor= "center", text = stats[i][x], font=('calibri',10), relief = "solid", borderwidth = 2)
                    label.grid(row = i, column = x, sticky = "nsew")

        frame_statistik.update_idletasks()
        canvas_statistik.config(scrollregion=canvas_statistik.bbox("all"))
        
        frame_footer = tk.Frame(mainframe)
        frame_footer.grid(row = 2, column = 0, sticky = "nsew")

        frame_footer.columnconfigure(0, weight = 1)
        frame_footer.columnconfigure(1, weight = 1)
        frame_footer.columnconfigure(2, weight = 1)
        frame_footer.columnconfigure(3, weight = 1)
        frame_footer.columnconfigure(4, weight = 1)
        frame_footer.columnconfigure(5, weight = 1)

        label = tk.Label(frame_footer, anchor= "center", text = f"{plays_sum[0]}", font=('calibri',10), relief = "solid", borderwidth = 2)
        label.grid(row = 0, column = 4, sticky = "nsew")

        label2 = tk.Label(frame_footer, anchor= "center", text = f"{games_sum[0]}", font=('calibri',10), relief = "solid", borderwidth = 2)
        label2.grid(row = 0, column = 2, sticky = "nsew")
        set_equal_column_widths([frame_header, frame_statistik, frame_footer])

    print("opened menu")
    def homepage(name, players, order, summary, actual):
        def calculate_game():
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
        def  disable_player_buttons():            
            length = len(players)
            print(order)
            print(players)
            button_index = []

            if length == 4:
                buttons = [radiobutton_player1, radiobutton_player2, radiobutton_player3, radiobutton_player4]
            elif length == 5:
                buttons = [radiobutton_player1, radiobutton_player2, radiobutton_player3, radiobutton_player4, radiobutton_player5]

            if length > 3:
                for i in order[3:]:
                    button_index.append(players.index(i))
                print(button_index)

                for button in buttons:
                    button.configure(state = "normal")

                for index in button_index:
                    buttons[index].configure(state = "disabled")
                    buttons[index].deselect()
                
                if radiobutton_player1["state"] == "normal":
                    buttons[0].select()
                elif radiobutton_player2["state"] == "normal":
                    buttons[1].select()
                elif radiobutton_player3["state"] == "normal":
                    buttons[2].select()
                
                calculate_game()

        print("started homepage")
        global changed
        changed = False
        
        def on_closing():
            global loaded
            global changed
            global old_filename
            move_temporary_files_to_storage()
            print(loaded, changed)
            if loaded and not changed:
                with open(f"saved_games\\{old_filename.split('.')[0]}.csv", "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(players)
                    writer.writerow(order)
                    writer.writerows(summary)
                    writer.writerow(actual)

                print(f"Die Datei {old_filename} wurde erfolgreich wiederhergestellt.")
            else:
                if actual[0] != "":
                    date = datetime.datetime.now().strftime("%y-%m-%d %H-%M")
                    date = f"{str(int(date.split('-')[0]) + 2000)}{date[2:]}"
                    filename = f"{date} {name.replace(' ', '#')}"

                    with open(f"saved_games\\{filename}.csv", "w", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerow(players)
                        writer.writerow(order)
                        writer.writerows(summary)
                        writer.writerow(actual)

                    print(f"Die Datei {filename} wurde erfolgreich erstellt.")

            window.destroy()

        def menu_homepage():
            global loaded
            global changed
            global old_filename
            print(loaded, changed)
            if loaded and not changed:
                with open(f"temporary_files\\{old_filename.split('.')[0]}.csv", "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(players)
                    writer.writerow(order)
                    writer.writerows(summary)
                    writer.writerow(actual)

                print(f"Die Datei {old_filename} wurde erfolgreich wiederhergestellt.")
            else:
                print(len(summary))
                if actual[0] != "":
                    date = datetime.datetime.now().strftime("%y-%m-%d %H-%M")
                    date = f"{str(int(date.split('-')[0]) + 2000)}{date[2:]}"
                    filename = f"{date} {name.replace(' ', '#')}"

                    with open(f"temporary_files\\{filename}.csv", "w", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerow(players)
                        writer.writerow(order)
                        writer.writerows(summary)
                        writer.writerow(actual)

                    print(f"Die Datei {filename} wurde erfolgreich erstellt.")
            # mainframe.grid_remove()
            # button_menu.grid_remove()
            show_menu()
        
        def scroll_to_bottom(canvas):
            canvas.yview_moveto(1.0)

        def draw_new_game():
            destroy_widgets_in_frame(frame_actual)

            label_geben.grid(row=0, column = players.index(order[0]) + 1)
            label_hören.grid(row=0, column = players.index(order[1]) + 1)
            label_sagen.grid(row=0, column = players.index(order[2]) + 1)

            for player in range(len(players) +1):
                
                text = actual[player]

                if player == 0 and len(text) > 20:
                    text = text[:17] + "..."

                label = tk.Label(frame_actual, anchor = "center", text = text, font = ('calibri',10), relief = "solid", borderwidth = 2)
                label.grid(row = 0, column = player, sticky = "nsew")

            last_row = frame_summary.grid_size()[1]-1
            for player in range(len(players) + 1):

                    text = summary[-1][player]

                    if player == 0 and len(text) > 20:
                        text = text[:17] + "..."

                    label = tk.Label(frame_summary, anchor= "center", text = text, font=('calibri',10), relief = "solid", borderwidth = 2)
                    label.grid(row = last_row +1, column = player, sticky = "nsew")

                    if len(summary) == 0 and player == 0:
                        label.configure(borderwidth = 0, relief = "flat")

                    if len(summary) > 0 and player > 0:
                        if summary[-1][player] > summary[-2][player]:
                            label.configure(bg= "green")
                        elif summary[-1][player] < summary[-2][player]:
                            label.configure(bg= "red")
            
            frame_summary.update_idletasks()
            canvas_summary.config(scrollregion=canvas_summary.bbox("all"))
            scroll_to_bottom(canvas_summary)
            set_equal_column_widths([frame_summary, frame_player_names, frame_actual, frame_geben])

        def add_new_game():
            
            nonlocal actual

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

            disable_player_buttons()

            global changed
            changed = True
            scroll_to_bottom(canvas_summary)
            draw_new_game()

        def delete_last_game():
            if len(summary) > 1:
                nonlocal actual
                order.insert(0, order.pop(-1))
                actual = summary[-1]
                summary.pop(-1)
                global changed
                changed = True

                disable_player_buttons()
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
        
        def bound_to_mousewheel(event):
            canvas_summary.bind_all("<MouseWheel>", on_mousewheel)

        def unbound_to_mousewheel(event):
            canvas_summary.unbind_all("<MouseWheel>")

        def on_mousewheel(event):
            canvas_summary.yview_scroll(int(-1*(event.delta/120)), "units")
        
        label_shader.grid_forget()
        frame_menu.grid_forget()
        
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

        button_menu = tk.Button(window, image= bild_menu, command = menu_homepage, borderwidth=0, state = "normal")
        button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "w")

        mainframe = tk.Frame(window)
        mainframe.grid(row = 1, column = 0)

        mainframe.rowconfigure(0, minsize=32)
        mainframe.rowconfigure(1, minsize=25)
        mainframe.rowconfigure(2, minsize=402)
        mainframe.rowconfigure(3, minsize=25)
        mainframe.rowconfigure(4, minsize=25)
        mainframe.rowconfigure(5, minsize=245)

        mainframe.columnconfigure(0, minsize=450)
        
        frame_games = tk.Frame(mainframe, highlightbackground = "black", highlightthickness = 2)
        frame_games.grid(row=1, column=0, sticky = "nsew", columnspan= 2, rowspan = 4)

        frame_games.rowconfigure(0, minsize=25)
        frame_games.rowconfigure(1, minsize=402)
        frame_games.rowconfigure(2, minsize=25)
        frame_games.rowconfigure(3, minsize=25)
        frame_games.columnconfigure(0, weight = 1, minsize=430)
        frame_games.columnconfigure(len(players) + 2, weight = 0)

        label_name = tk.Label(mainframe, anchor= "center", text = f"{name.replace('#', ' ')}", font=('calibri', 15))
        label_name.grid(row=0, column=0, sticky = "nsew", columnspan= 2)

        frame_player_names = tk.Frame(frame_games)
        frame_player_names.grid(row = 0, column = 0, sticky= "nsew")

        for i in range(len(players) + 1):
            frame_player_names.columnconfigure(i, weight = 1)

        for i in range(len(players)):
            text = players[i]

            if len(text) > 10:
                text = text[:7] + "..."

            label = tk.Label(frame_player_names, anchor= "center", text = text, font=('calibri',10))
            label.grid(row = 0, column = i + 1, sticky = "nsew")

        def on_canvas_configure(event):
            canvas_summary.configure(scrollregion=canvas_summary.bbox("all"))

        canvas_summary = tk.Canvas(frame_games)
        canvas_summary.grid(row = 1, column = 0, sticky = "nsew")

        scrollbar_summary = tk.Scrollbar(frame_games, command=canvas_summary.yview)
        scrollbar_summary.grid(row = 0, column = 1, sticky = "ns", rowspan = 4)
        canvas_summary.configure(yscrollcommand=scrollbar_summary.set)

        frame_summary = tk.Frame(canvas_summary)
        canvas_summary.create_window((0, 0), window=frame_summary, anchor="nw", width = 430)

        frame_summary.bind("<Configure>", on_canvas_configure)
        canvas_summary.bind('<Enter>', bound_to_mousewheel)
        canvas_summary.bind('<Leave>', unbound_to_mousewheel)

        for i in range(len(players) + 1):
            frame_summary.columnconfigure(i, weight = 1)
        frame_summary.columnconfigure(len(players) + 2, weight = 0)

        print(len(summary))
        print(players)
        for game in range(len(summary)):
            for player in range(len(players) + 1):
                # print("draw game")
                text = summary[game][player]

                if player == 0 and len(text) > 20:
                    text = text[:17] + "..."

                label = tk.Label(frame_summary, anchor= "center", text = text, font=('calibri',10), relief = "solid", borderwidth = 2)
                label.grid(row = game + 1, column = player, sticky = "nsew")

                if game == 0 and player == 0:
                    label.configure(borderwidth = 0, relief = "flat")

                if game > 0 and player > 0:
                    if summary[game][player] > summary[game - 1][player]:
                        label.configure(bg= "green")
                    elif summary[game][player] < summary[game - 1][player]:
                        label.configure(bg= "red")
        frame_summary.update_idletasks()
        canvas_summary.config(scrollregion=canvas_summary.bbox("all"))
        scroll_to_bottom(canvas_summary)

        frame_actual = tk.Frame(frame_games)
        frame_actual.grid(row=2, column=0, sticky = "nsew")
        for i in range(len(players) + 1):
            frame_actual.columnconfigure(i, weight = 1)
        
        for player in range(len(players) + 1):
            text = actual[player]

            if player == 0 and len(text) > 20:
                text = text[:17] + "..."
                    
            label = tk.Label(frame_actual, anchor = "center", text = text, font = ('calibri',10), relief = "solid", borderwidth = 2)
            label.grid(row = 0, column = player, sticky = "nsew")

        frame_input = tk.Frame(mainframe, highlightbackground = "black", highlightthickness = 2)
        frame_input.grid(row=5, column=0, sticky = "nsew", columnspan= 2)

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

        text = players[0]
        if len(text) > 10:
            text = text[:7] + "..."

        radiobutton_player1 = tk.Radiobutton(frame_input, text = text, variable = var_player, value = 0, indicatoron= 0, command = calculate_game)
        radiobutton_player1.grid(row = 0, column = 1, sticky = "nsew", padx= 1, pady= 1)

        text = players[1]
        if len(text) > 10:
            text = text[:7] + "..."

        radiobutton_player2 = tk.Radiobutton(frame_input, text = text, variable = var_player, value = 1, indicatoron= 0, command = calculate_game)
        radiobutton_player2.grid(row = 0, column = 2, sticky = "nsew", padx= 1, pady= 1)

        text = players[2]
        if len(text) > 10:
            text = text[:7] + "..."

        radiobutton_player3 = tk.Radiobutton(frame_input, text = text, variable = var_player, value = 2, indicatoron= 0, command = calculate_game)
        radiobutton_player3.grid(row = 0, column = 3, sticky = "nsew", padx= 1, pady= 1)
        
        if len(players) >= 4:
            text = players[3]
            if len(text) > 10:
                text = text[:7] + "..."
            radiobutton_player4 = tk.Radiobutton(frame_input, text = text, variable = var_player, value = 3, indicatoron= 0, command = calculate_game)
            radiobutton_player4.grid(row = 0, column = 4, sticky = "nsew", padx= 1, pady= 1)

        if len(players) == 5:
            text = players[4]
            if len(text) > 10:
                text = text[:7] + "..."
            radiobutton_player5 = tk.Radiobutton(frame_input, text = text, variable = var_player, value = 4, indicatoron= 0, command = calculate_game)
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

        label_rechnung = tk.Label(frame_input, text = "", anchor="center")
        label_rechnung.grid(row = 7, column = 0, columnspan = 6, sticky = "nsew", padx= 1, pady= 1)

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
        button_hinzufügen.grid(row = 8, column = 3, sticky = "nsew", padx= 1, pady= 1)

        button_löschen = tk.Button(frame_input, text = "Löschen", command = delete_last_game)
        button_löschen.grid(row = 8, column = 4, sticky = "nsew", padx= 1, pady= 1)

        button_beenden = tk.Button(frame_input, text = "Beenden", command = menu_homepage)
        button_beenden.grid(row = 8, column = 5, sticky = "nsew", padx= 1, pady= 1)

        frame_geben = tk.Frame(frame_games)
        frame_geben.grid(row=3, column=0, sticky = "nsew")
        for i in range(len(players) + 1):
            frame_geben.columnconfigure(i, weight = 1)

        label_geben = tk.Label(frame_geben, text= "Geben")
        label_geben.grid(row=0, column = players.index(order[0]) + 1)

        label_hören = tk.Label(frame_geben, text= "Hören")
        label_hören.grid(row=0, column = players.index(order[1]) + 1)

        label_sagen = tk.Label(frame_geben, text= "Sagen")
        label_sagen.grid(row=0, column = players.index(order[2]) + 1)

        set_equal_column_widths([frame_summary, frame_player_names, frame_actual, frame_geben])
        disable_player_buttons()

        check_status()

        window.protocol("WM_DELETE_WINDOW", on_closing)

    def new_game():

        var_players = tk.IntVar()

        for widget in window.winfo_children():
            widget.grid_forget()

        print("Neues Spiel")
        entries = []
        players_new = []
        order_new = []
        actual_new = [""]

        def validate_entry_input(P):
            if "," in P or "." in P:
                return False
            else:
                return True
        vcmd_entry = (window.register(validate_entry_input), "%P")

        def create_players_entries():
            entries_content = []
            frame_players.grid_forget()

            frame_players_new = tk.Frame(mainframe)
            frame_players_new.grid(row=2, column=0, sticky = "nsew", columnspan= 2, rowspan = 5)
            frame_players_new.columnconfigure(0, minsize=100)
            frame_players_new.columnconfigure(1, minsize=345)

            print(entries)
            entries_content = [entry.get() for entry in entries]
            print(entries_content)
            
            entries.clear()
            
            for i in range(int(var_players.get()) + 3):
                label_entry_players = tk.Label(frame_players_new, anchor= "w", text = f"Spieler {i+1}:", font=('calibri', 13))
                label_entry_players.grid(row=i, column=0, padx = 2, pady = 2, sticky = "nsew")

                entry_player = tk.Entry(frame_players_new, validate = "key", validatecommand = vcmd_entry)
                entry_player.grid(row=i, column=1, padx = 2, pady = 2, sticky = "nsew")

                entries.append(entry_player)

                if i < len(entries_content):
                    print(entries_content[i])
                    entry_player.insert(0, entries_content[i])
            
            entries_content.clear()

        def go_on():
            non_empty_entries = [entry.get() for entry in entries if entry.get() != ""]
            print(entry_name.get() != "")
            print(int(len(non_empty_entries)) == int(var_players.get()) + 3)
            print(len(non_empty_entries))
            print(var_players.get())

            if entry_name.get() != "" and int(len(non_empty_entries)) == int(var_players.get() + 3):
                players_new.clear()
                name_new = entry_name.get()
                for entry in entries:
                    players_new.append(entry.get().upper()[0] + entry.get().lower()[1:])
                    if entry.get().upper()[0] + entry.get().lower()[1:] not in all_players:
                        all_players.append(entry.get().upper()[0] + entry.get().lower()[1:])
                    order_new.append(entry.get().upper()[0] + entry.get().lower()[1:])
                    actual_new.append(0)
                mainframe.grid_forget()
                button_menu.grid_forget()
                print(all_players)
                move_temporary_files_to_storage()
                global loaded
                loaded = False
                homepage(name = name_new, players = players_new, order = order_new, summary = [], actual = actual_new)
            
            else:
                label_warning.configure(text= "Geben Sie den Namen des Spiels und \n die Namen aller Spieler ein.")
                if entry_name.get() == "":
                    entry_name.configure(highlightcolor = "red", highlightthickness= 2, highlightbackground= "red")
                else:
                    entry_name.configure(highlightthickness = 0)
                for i in entries:
                    if i.get() == "":
                        i.configure(highlightcolor = "red", highlightthickness= 2, highlightbackground= "red")
                    else:
                        i.configure(highlightthickness = 0)

        window.rowconfigure(0, minsize=40)
        window.rowconfigure(1, minsize=760)

        window.columnconfigure(0, minsize=450)

        button_menu = tk.Button(window, image= bild_menu, command = show_menu, borderwidth=0)
        button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "w")

        mainframe = tk.Frame(window)
        mainframe.grid(row = 1, column = 0)

        mainframe.rowconfigure(0, minsize=35)
        mainframe.rowconfigure(1, minsize=35)
        mainframe.rowconfigure(2, minsize=35)
        mainframe.rowconfigure(3, minsize=35)
        mainframe.rowconfigure(4, minsize=35)
        mainframe.rowconfigure(5, minsize=35)
        mainframe.rowconfigure(6, minsize=35)
        mainframe.rowconfigure(7, minsize=35)

        mainframe.columnconfigure(0, minsize=100)
        mainframe.columnconfigure(1, minsize=345)

        label_entry_name = tk.Label(mainframe, anchor= "w", text = "Name", font=('calibri', 13))
        label_entry_name.grid(row=0, column=0, padx = 2, pady = 2, sticky = "nsew")

        entry_name = tk.Entry(mainframe, validate = "key", validatecommand = vcmd_entry)
        entry_name.grid(row=0, column=1, padx = 2, pady = 2, sticky = "nsew")

        label_entry_players = tk.Label(mainframe, anchor= "w", text = "Spielerzahl", font=('calibri', 13))
        label_entry_players.grid(row=1, column=0, padx = 2, pady = 2, sticky = "nsew")

        frame_players_input = tk.Frame(mainframe)
        frame_players_input.grid(row = 1, column = 1, padx = 2, pady = 2, sticky = "nsew")

        for i in range(3):
            frame_players_input.columnconfigure(i, weight = 1)

        player_3 = tk.Radiobutton(frame_players_input, text = "3", variable = var_players, value = 0, indicatoron= 0, command = create_players_entries)
        player_3.grid(row = 0, column = 0, sticky = "nsew")

        player_4 = tk.Radiobutton(frame_players_input, text = "4", variable = var_players, value = 1, indicatoron= 0, command = create_players_entries)
        player_4.grid(row = 0, column = 1, sticky = "nsew")

        player_5 = tk.Radiobutton(frame_players_input, text = "5", variable = var_players, value = 2, indicatoron= 0, command = create_players_entries)
        player_5.grid(row = 0, column = 2, sticky = "nsew")

        frame_players = tk.Frame(mainframe)
        frame_players.grid(row=2, column=0, sticky = "nsew", columnspan= 2, rowspan = 5)

        label_warning = tk.Label(mainframe, anchor= "center", text = "", font=('calibri', 10))
        label_warning.grid(row= 7, column = 0, columnspan = 2)

        button_go_on = tk.Button(mainframe, text = "Weiter", command = go_on)
        button_go_on.grid(row=8, column=0, columnspan=2)

        create_players_entries()
    
    def delete_clicked_file(frame):
        label_text = frame.winfo_children()[0].cget("text")
        date = frame.winfo_children()[2].cget('text').split(' ')[0]
        time = frame.winfo_children()[2].cget('text').split(' ')[1].replace(":", "-")
        label_date_text = f"{date.split('.')[2]}-{date.split('.')[1]}-{date.split('.')[0]} {time}"
        file = f"{label_date_text} {label_text}.csv"

        response = messagebox.askquestion("", f"Sind Sie sicher, dass Sie das Spiel {label_date_text} {label_text} löschen möchten?")

        if response == "yes":
            print(file)
            os.remove(os.path.join("saved_games", file))
            frame.grid_remove()
    
    def frame_clicked(frame):
        move_temporary_files_to_storage()
        rows = []
        label_text = frame.winfo_children()[0].cget("text")
        date = frame.winfo_children()[2].cget('text').split(' ')[0]
        time = frame.winfo_children()[2].cget('text').split(' ')[1].replace(":", "-")
        label_date_text = f"{date.split('.')[2]}-{date.split('.')[1]}-{date.split('.')[0]} {time}"
        file = f"{label_date_text} {label_text.replace(' ', '#')}.csv"
        print(file)
        global old_filename
        old_filename = file
        print(old_filename)

        with open(os.path.join("saved_games", file), "r") as f:
            csvreader = csv.reader(f, delimiter= "\n")
            for row in csvreader:
                 rows.append(row)

        name_loaded = label_text.replace(' ', '#')
        players_loaded = [player for player in rows[0][0].split(",")]
        print(players_loaded)
        order_loaded = [player for player in rows[1][0].split(",")]
        print(order_loaded)
        summary_loaded = []
        help = [row for row in rows if rows.index(row) > 1]
        summary_loaded.clear()
        for i in range(len(help)):
            index = help[i][0].split(",")
            for x in range(len(index)):
                if x > 0:
                    print(type(index[x]))
                    index[x] = int(index[x])
                    print(type(index[x]))
            summary_loaded.append(index)
        old_summary.append(len(summary_loaded))
        print(summary_loaded)
        actual_loaded = summary_loaded[-1]
        print(actual_loaded)
        summary_loaded.pop(-1)
        print("loaded")
        global loaded
        loaded = True
        print(old_filename)
        os.remove(f"saved_games\\{file}")
        homepage(name = name_loaded, players = players_loaded, order = order_loaded, summary = summary_loaded, actual = actual_loaded)
                 
    def close_menu():
        for i in os.listdir("temporary_files"):
            os.remove(os.path.join("temporary_files", i))
            print("deleted file: ", i)
        print("closed menu")
        button_menu.grid()
        mainframe.grid()
        frame_menu.grid_forget()
        label_shader.grid_forget()

    def on_canvas_configure(event):
        canvas_saved_games.configure(scrollregion=canvas_saved_games.bbox("all"))
    
    def bound_to_mousewheel(event):
        canvas_saved_games.bind_all("<MouseWheel>", on_mousewheel)

    def unbound_to_mousewheel(event):
        canvas_saved_games.unbind_all("<MouseWheel>")

    def on_mousewheel(event):
        canvas_saved_games.yview_scroll(int(-1*(event.delta/120)), "units")

    button_menu.grid_remove()
    mainframe.grid_remove()

    label_shader = tk.Label(window, image = bild_shader)
    label_shader.grid(row = 0, column = 2)

    frame_menu = tk.Frame(window)
    frame_menu.grid(row = 0, column = 0, sticky = "nsew")
    frame_menu.columnconfigure(0, weight = 0, minsize = 170)
    frame_menu.columnconfigure(1, weight = 0)
    frame_menu.rowconfigure(0, weight = 0)
    frame_menu.rowconfigure(1, weight = 0)
    frame_menu.rowconfigure(2, weight = 0)
    frame_menu.rowconfigure(3, weight = 1)                               

    button_close_menu = tk.Button(frame_menu, image= bild_close_menu, command = close_menu, borderwidth=0, anchor= "w", state = button_close_menu_state)
    button_close_menu.grid(row = 0, column = 0, sticky = "nsew")

    button_new_game = tk.Button(frame_menu, text = "+ Neues Spiel", font=("Arial", 15), anchor= "center", command = new_game, borderwidth = 0)
    button_new_game.grid(row = 1, column = 0, sticky = "nsew", columnspan =2)

    button_statistik = tk.Button(frame_menu, text = "Statistik", font=("Arial", 15), anchor= "center", command = statistik, borderwidth = 0)
    button_statistik.grid(row = 2, column = 0, sticky = "nsew", columnspan =2)

    canvas_saved_games = tk.Canvas(frame_menu, width= 150)
    canvas_saved_games.grid(row = 3, column = 0, sticky= "nsew")

    scrollbar_summary = tk.Scrollbar(frame_menu, command=canvas_saved_games.yview)
    scrollbar_summary.grid(row = 3, column = 1, sticky = "ns", pady=5)
    canvas_saved_games.configure(yscrollcommand=scrollbar_summary.set)

    frame_canvas = tk.Frame(canvas_saved_games)
    canvas_saved_games.create_window((0, 0), window=frame_canvas, anchor="nw", width = 170)

    frame_canvas.bind("<Configure>", on_canvas_configure)
    canvas_saved_games.bind('<Enter>', bound_to_mousewheel)
    canvas_saved_games.bind('<Leave>', unbound_to_mousewheel)

    frame_canvas.columnconfigure(0, weight= 1)

    games = os.listdir(os.path.join("..", "onedirectory", "saved_games"))
    print(games)
    if len(games)> 0:
            for i in range(len(games)):
                print(i, games[i], len(games[i].split('_')))

                if len(games[i].split('_')) == 1:
                    print("found game")
                    frame = tk.Frame(frame_canvas)
                    frame.grid(row = i, column = 0, sticky = "nsew")
                    frame.columnconfigure(0, weight=1)
                    frame.rowconfigure(0, weight=1)
                    label = tk.Label(frame, text = f"{(games[i].split('.')[0]).split(' ')[-1].replace('#', ' ')}", font=("Arial", 15), anchor= "w")
                    label.grid(row = 0, column = 0, sticky= "w")
                    button_delete = tk.Label(frame, image = image_papierkorb)
                    button_delete.grid(row=0, column = 1, rowspan = 2, padx = 3)
                    label_date = tk.Label(frame, text = f"{(games[i].split('.')[0]).split(' ')[0].split('-')[2]}.{(games[i].split('.')[0]).split(' ')[0].split('-')[1]}.{(games[i].split('.')[0]).split(' ')[0].split('-')[0]} {(games[i].split('.')[0]).split(' ')[1].replace('-', ':')}", font=("Arial", 8), anchor = "se")
                    label_date.grid(row = 1, column = 0, sticky = "e")
                    button_delete.bind("<Button-1>", lambda event, f=frame: delete_clicked_file(f))
                    frame.bind("<Button-1>",  lambda event, f=frame: frame_clicked(f))
                    label.bind("<Button-1>",  lambda event, f=frame: frame_clicked(f))
                    label_date.bind("<Button-1>",  lambda event, f=frame: frame_clicked(f))
    frame_canvas.update_idletasks()
    canvas_saved_games.config(scrollregion=canvas_saved_games.bbox("all"))

window = tk.Tk()
window.title("Skatzähler")
window.geometry("450x800")

window.columnconfigure(0, minsize= 180)
window.columnconfigure(1, minsize= 270)

image_papierkorb = tk.PhotoImage(file = "papierkorb.png")
bild_close_menu = tk.PhotoImage(file="close_menu.png")
bild_shader = tk.PhotoImage(file="shader.png")

bild_menu = tk.PhotoImage(file="Menu.png")
button_menu = tk.Button(window, image= bild_menu, command = show_menu, borderwidth=0)
button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "nw")

mainframe = tk.Frame(window)
mainframe.grid(row = 1, column = 0)

# delete_old_games()
show_menu(button_close_menu_state = "disabled")

window.mainloop()