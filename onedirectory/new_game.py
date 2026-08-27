import tkinter as tk

from functions import move_temporary_files_to_storage, destroy_widgets_in_frame

# get starting values for new game
def new_game(window: tk.Tk, mainframe: tk.Frame, frame_menu: tk.Frame, label_shader: tk.Label, images):
        from show_menu import show_menu
        from homepage import homepage

        var_players = tk.IntVar()

        for widget in window.winfo_children():
            widget.grid_forget()

        print("Neues Spiel")
        entries = []
        players_new = []
        order_new = []
        actual_new = [""]

        def validate_entry_input(P):
            if "," in P or "." in P or "/" in P or ":" in P or "*" in P or "?" in P or "<" in P or ">" in P or "|" in P:
                return False
            else:
                return True
        vcmd_entry = (window.register(validate_entry_input), "%P")

        # create wished number of input fields
        def create_players_entries():
            entries_content = []
            frame_players.grid_forget()

            frame_players_new = tk.Frame(mainframe)
            frame_players_new.grid(row = 2, column = 0, sticky = "nsew", columnspan = 2, rowspan = 5)
            frame_players_new.columnconfigure(0, minsize = 100)
            frame_players_new.columnconfigure(1, minsize = 345)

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

        # starting game
        def go_on():
            non_empty_entries = [entry.get() for entry in entries if entry.get() != ""]
            print(entry_name.get() != "")
            print(int(len(non_empty_entries)) == int(var_players.get()) + 3)
            print(len(non_empty_entries))
            print(var_players.get())

            # go to homepage if all necessary inputs are given
            if entry_name.get() != "" and int(len(non_empty_entries)) == int(var_players.get() + 3):
                players_new.clear()
                name_new = entry_name.get()
                for entry in entries:
                    players_new.append(entry.get().upper()[0] + entry.get().lower()[1:])
                    order_new.append(entry.get().upper()[0] + entry.get().lower()[1:])
                    actual_new.append(0)
                mainframe.grid_forget()
                button_menu.grid_forget()
                move_temporary_files_to_storage()

                loaded = False
                homepage(window, mainframe, frame_menu, label_shader, images, name = name_new, players = players_new, order = order_new, summary = [], actual = actual_new, loaded = loaded)
            
            # else return warning to fill out missing fields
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

        # remove old menu elements
        frame_menu.grid_forget()
        label_shader.grid_forget()

        # design new elements
        window.rowconfigure(0, minsize=40)
        window.rowconfigure(1, minsize=760)

        window.columnconfigure(0, minsize=450)

        button_menu = tk.Button(window, image= images[1], command = lambda: show_menu(window, mainframe, button_menu, images), borderwidth = 0)
        button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "w")

        destroy_widgets_in_frame(mainframe)
        mainframe.grid(row = 1, column = 0, sticky = "nsew")

        mainframe.rowconfigure(0, minsize = 35)
        mainframe.rowconfigure(1, minsize = 35)
        mainframe.rowconfigure(2, minsize = 35)
        mainframe.rowconfigure(3, minsize = 35)
        mainframe.rowconfigure(4, minsize = 35)
        mainframe.rowconfigure(5, minsize = 35)
        mainframe.rowconfigure(6, minsize = 35)
        mainframe.rowconfigure(7, minsize = 35)

        mainframe.columnconfigure(0, minsize = 100)
        mainframe.columnconfigure(1, minsize = 345)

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