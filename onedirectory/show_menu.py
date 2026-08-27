import os
import tkinter as tk
import csv

from functions import on_canvas_configure, bound_to_mousewheel, unbound_to_mousewheel, delete_clicked_file, move_temporary_files_to_storage

# design and functionality of slide menu
def show_menu(window: tk.Tk, mainframe: tk.Frame, button_menu: tk.Button, images, button_close_menu_state = "normal"):       
    from statistik import statistik
    from new_game import new_game
    from homepage import homepage

    # remove menu elements and redesign former page
    def close_menu():
        # delete temporary files if existing
        for i in os.listdir("temporary_files"):
            os.remove(os.path.join("temporary_files", i))
            print("deleted file: ", i)
        print("closed menu")

        button_menu.grid()
        mainframe.grid()
        frame_menu.grid_forget()
        label_shader.grid_forget()
    
    # opening saved game with old data
    def frame_clicked(frame):
        move_temporary_files_to_storage()
        rows = []
        label_text = frame.winfo_children()[0].cget("text")
        date = frame.winfo_children()[2].cget('text').split(' ')[0]
        time = frame.winfo_children()[2].cget('text').split(' ')[1].replace(":", "-")
        label_date_text = f"{date.split('.')[2]}-{date.split('.')[1]}-{date.split('.')[0]} {time}"
        file = f"{label_date_text} {label_text.replace(' ', '#')}.csv"
        print(file)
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
        print(summary_loaded)
        actual_loaded = summary_loaded[-1]
        print(actual_loaded)
        summary_loaded.pop(-1)
        print("loaded")
        global loaded
        loaded = True
        print(old_filename)
        os.remove(f"saved_games\\{file}")
        homepage(window, mainframe, frame_menu, label_shader, images, name = name_loaded, players = players_loaded, order = order_loaded, summary = summary_loaded, actual = actual_loaded, loaded=True, old_filename = old_filename)

    # remove former page
    button_menu.grid_remove()
    mainframe.grid_remove()

    # create menu elements
    label_shader = tk.Label(window, image = images[0])
    label_shader.grid(row = 0, column = 2)

    frame_menu = tk.Frame(window)
    frame_menu.grid(row = 0, column = 0, sticky = "nsew")
    frame_menu.columnconfigure(0, weight = 0, minsize = 170)
    frame_menu.columnconfigure(1, weight = 0)
    frame_menu.rowconfigure(0, weight = 0)
    frame_menu.rowconfigure(1, weight = 0)
    frame_menu.rowconfigure(2, weight = 0)
    frame_menu.rowconfigure(3, weight = 1)                               

    button_close_menu = tk.Button(frame_menu, image= images[2], command = close_menu, borderwidth=0, anchor= "w", state = button_close_menu_state)
    button_close_menu.grid(row = 0, column = 0, sticky = "nsew")

    button_new_game = tk.Button(frame_menu, text = "+ Neues Spiel", font=("Arial", 15), anchor= "center", command = lambda: new_game(window, mainframe, frame_menu, label_shader, images), borderwidth = 0)
    button_new_game.grid(row = 1, column = 0, sticky = "nsew", columnspan =2)

    button_statistik = tk.Button(frame_menu, text = "Statistik", font=("Arial", 15), anchor= "center", command = lambda: statistik(window, mainframe, frame_menu, label_shader, images), borderwidth = 0)
    button_statistik.grid(row = 2, column = 0, sticky = "nsew", columnspan =2)

    canvas_saved_games = tk.Canvas(frame_menu, width= 150)
    canvas_saved_games.grid(row = 3, column = 0, sticky= "nsew")

    scrollbar_summary = tk.Scrollbar(frame_menu, command=canvas_saved_games.yview)
    scrollbar_summary.grid(row = 3, column = 1, sticky = "ns", pady=5)
    canvas_saved_games.configure(yscrollcommand=scrollbar_summary.set)

    frame_canvas = tk.Frame(canvas_saved_games)
    canvas_saved_games.create_window((0, 0), window=frame_canvas, anchor="nw", width = 170)

    frame_canvas.bind("<Configure>", lambda event, canvas = canvas_saved_games: on_canvas_configure(event, canvas))
    canvas_saved_games.bind('<Enter>', lambda event, canvas = canvas_saved_games: bound_to_mousewheel(event, canvas))
    canvas_saved_games.bind('<Leave>', lambda event, canvas = canvas_saved_games: unbound_to_mousewheel(event, canvas))

    frame_canvas.columnconfigure(0, weight= 1)

    # list all saved games
    games = os.listdir("saved_games")
    print(games)
    if len(games) > 0:
            for i in games:
                print(i, len(i.split('_')))

                if len(i.split('_')) == 1:
                    file_name = i.split('.')[0].split(' ')
                    print("found game")
                    frame = tk.Frame(frame_canvas)
                    frame.grid(row = games.index(i), column = 0, sticky = "nsew")
                    frame.columnconfigure(0, weight = 1)
                    frame.rowconfigure(0, weight = 1)
                    label = tk.Label(frame, text = f"{file_name[-1].replace('#', ' ')}", font=("Arial", 15), anchor= "w")
                    label.grid(row = 0, column = 0, sticky= "w")
                    button_delete = tk.Label(frame, image = images[3])
                    button_delete.grid(row = 0, column = 1, rowspan = 2, padx = 3)
                    label_date = tk.Label(frame, text = f"{file_name[0].split('-')[2]}.{file_name[0].split('-')[1]}.{file_name[0].split('-')[0]} {file_name[1].replace('-', ':')}", font=("Arial", 8), anchor = "se")
                    label_date.grid(row = 1, column = 0, sticky = "e")
                    button_delete.bind("<Button-1>", lambda event, f = frame: delete_clicked_file(f))
                    frame.bind("<Button-1>",  lambda event, f = frame: frame_clicked(f))
                    label.bind("<Button-1>",  lambda event, f = frame: frame_clicked(f))
                    label_date.bind("<Button-1>",  lambda event, f = frame: frame_clicked(f))
    
    frame_canvas.update_idletasks()
    canvas_saved_games.config(scrollregion=canvas_saved_games.bbox("all"))