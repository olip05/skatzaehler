import tkinter as tk
import csv
import datetime

from functions import move_temporary_files_to_storage, on_canvas_configure, set_equal_column_widths, bound_to_mousewheel,unbound_to_mousewheel, destroy_widgets_in_frame

# main page with possibilities to edit games
def homepage(window: tk.Tk, mainframe: tk.Frame, frame_menu: tk.Frame, label_shader: tk.Label, images, name, players, order, summary, actual, loaded, old_filename = None):
        from show_menu import show_menu

        # calculating value of current input
        def calculate_game():
            # analysing buttons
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
            
            # calculating value of play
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

            # changing prompt to player and how much points hes loosing/winning
            if spielausgang == "Sieg":
                label_rechnung.configure(text = f"{player} gewinnt {spielwert} Punkte")
            elif spielausgang == "Niederlage":
                label_rechnung.configure(text = f"{player} verliert {spielwert *-1} Punkte")

        # disabling not playing players buttons
        def disable_player_buttons():            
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
        changed = False
        
        # define behaving when closing window
        def on_closing(loaded, changed, old_filename):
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

        # special menu openeing method from homepage
        def menu_homepage(loaded, changed, old_filename):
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

            show_menu(window, mainframe, button_menu, images)
        
        def scroll_to_bottom(canvas):
            canvas.yview_moveto(1.0)
        
        # drawing new point fields to summary frame
        def draw_new_game(delete = False):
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

            last_row = frame_summary.grid_size()[1] - 1
            if len(summary) == 0: 
                last_row = -1

            if delete == False:
                for player in range(len(players) + 1):
                    text = summary[-1][player]
                    if player == 0 and len(text) > 20:
                        text = text[:17] + "..."

                    label = tk.Label(frame_summary, anchor= "center", text = text, font=('calibri',10), relief = "solid", borderwidth = 2)
                    label.grid(row = last_row + 1, column = player, sticky = "nsew")

                    
                    if len(summary) > 1 and player > 0:
                        if summary[-1][player] > summary[-2][player]:
                            label.configure(bg= "green")
                        elif summary[-1][player] < summary[-2][player]:
                            label.configure(bg= "red")
            else:
                for widget in frame_summary.grid_slaves(row = last_row):
                    widget.destroy()
            
            frame_summary.update_idletasks()
            canvas_summary.config(scrollregion=canvas_summary.bbox("all"))
            scroll_to_bottom(canvas_summary)
            set_equal_column_widths([frame_summary, frame_player_names, frame_actual, frame_geben])

        # add new game to summary and updating current points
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
            points = []

            points.append("")
            for i in range(len(players)):
                if i == players.index(player):
                    points.append(int(spielwert))
                else:
                    points.append(int(0))
            
            actual = [element1 + element2 for (element1, element2) in zip(actual, points) if actual.index(element1) > 0]
            actual.insert(0, f"{name_game}")

            disable_player_buttons()

            nonlocal changed
            changed = True
            scroll_to_bottom(canvas_summary)
            draw_new_game()

        def delete_last_game():
            if len(summary) > 1:
                nonlocal actual
                order.insert(0, order.pop(-1))
                actual = summary[-1]
                summary.pop(-1)
                nonlocal changed
                changed = True

                disable_player_buttons()
                draw_new_game(delete = True)

        # disable buttons if not allowed to be choosed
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
        
        # create new elements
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

        button_menu = tk.Button(window, image= images[1], command = lambda: menu_homepage(loaded, changed, old_filename), borderwidth=0, state = "normal")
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

        canvas_summary = tk.Canvas(frame_games)
        canvas_summary.grid(row = 1, column = 0, sticky = "nsew")

        scrollbar_summary = tk.Scrollbar(frame_games, command=canvas_summary.yview)
        scrollbar_summary.grid(row = 0, column = 1, sticky = "ns", rowspan = 4)
        canvas_summary.configure(yscrollcommand=scrollbar_summary.set)

        frame_summary = tk.Frame(canvas_summary)
        canvas_summary.create_window((0, 0), window=frame_summary, anchor="nw", width = 430)

        frame_summary.bind("<Configure>",lambda event, canvas = canvas_summary: on_canvas_configure(event, canvas))
        canvas_summary.bind('<Enter>', lambda event, canvas = canvas_summary: bound_to_mousewheel(event, canvas))
        canvas_summary.bind('<Leave>', lambda event, canvas = canvas_summary: unbound_to_mousewheel(event, canvas))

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

        window.protocol("WM_DELETE_WINDOW", lambda: on_closing(loaded, changed, old_filename))