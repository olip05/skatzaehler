import tkinter as tk
import os
import csv


def show_menu():

    def new_game():
         pass
    
    frames = []
    def frame_clicked(frame):
        rows = []
        label_text = frame.winfo_children()[0].cget("text")
        label_date_text = frame.winfo_children()[1].cget("text").replace(".", "-").replace(":","-")
        file = f"{label_date_text} {label_text}.csv"
        print(file)

        with open(os.path.join("saved_games", file), "r") as f:
            csvreader = csv.reader(f, delimiter= "\n")
            for row in csvreader:
                 rows.append(row)
        
        name = label_text
        players = rows[0]
        order = rows[1]
        summary = [row for row in rows if rows.index(row) > 1]
        actual = summary[-1]
        summary.pop(-1)

        print(players)
        print(order)
        print(summary)
        print(actual)

        return name, players, order, summary, actual
                 

    def close_menu():
        button_menu.grid()
        mainframe.grid()
        frame_menu.grid_forget()
        label_shader.grid_forget()

    def on_canvas_configure(event):
        canvas_saved_games.configure(scrollregion=canvas_saved_games.bbox("all"))

    button_menu.grid_remove()
    mainframe.grid_remove()

    label_shader = tk.Label(window, image = bild_shader)
    label_shader.grid(row = 0, column = 1)

    frame_menu = tk.Frame(window)
    frame_menu.grid(row = 0, column = 0, sticky = "nsew")
    frame_menu.columnconfigure(0, weight = 0, minsize = 170)
    frame_menu.columnconfigure(1, weight = 0)
    frame_menu.rowconfigure(0, weight = 0)
    frame_menu.rowconfigure(1, weight = 0)
    frame_menu.rowconfigure(2, weight = 1)
                               

    button_close_menu = tk.Button(frame_menu, image= bild_close_menu, command = close_menu, borderwidth=0, anchor= "w")
    button_close_menu.grid(row = 0, column = 0, sticky = "nsew")

    button_new_game = tk.Button(frame_menu, text = "+ Neues Spiel", font=("Arial", 15), anchor= "center", command = new_game, borderwidth = 0)
    button_new_game.grid(row = 1, column = 0, sticky = "nsew", columnspan =2)

    canvas_saved_games = tk.Canvas(frame_menu, width= 150)
    canvas_saved_games.grid(row = 2, column = 0, sticky= "nsew")

    scrollbar_summary = tk.Scrollbar(frame_menu, command=canvas_saved_games.yview)
    scrollbar_summary.grid(row = 2, column = 1, sticky = "ns", pady=5)
    canvas_saved_games.configure(yscrollcommand=scrollbar_summary.set)

    frame_canvas = tk.Frame(canvas_saved_games)
    canvas_saved_games.create_window((0, 0), window=frame_canvas, anchor="nw", width = 170)

    frame_canvas.bind("<Configure>", on_canvas_configure)

    frame_canvas.columnconfigure(0, weight= 1)

    games = os.listdir(os.path.join("..", "Skatzähler", "saved_games"))
    if len(games)> 0:
            for i in range(len(games)):
                frame = tk.Frame(frame_canvas)
                frame.grid(row = i, column = 0, sticky = "nsew")
                frame.columnconfigure(0, weight=1)
                frame.rowconfigure(0, weight=1)
                label = tk.Label(frame, text = f"{(games[i].split('.')[0]).split(' ')[-1]}", font=("Arial", 15), anchor= "w")
                label.grid(row = 0, column = 0, sticky= "w", columnspan = 2)
                label_date = tk.Label(frame, text = f"{(games[i].split('.')[0]).split(' ')[0].replace('-', '.')} {(games[i].split('.')[0]).split(' ')[1].replace('-', ':')}", font=("Arial", 8), anchor = "se")
                label_date.grid(row = 1, column = 1, sticky = "se")
                frames.append(frame)
                frame.bind("<Button-1>",  lambda event, f=frame: frame_clicked(f))
                label.bind("<Button-1>",  lambda event, f=frame: frame_clicked(f))
                label_date.bind("<Button-1>",  lambda event, f=frame: frame_clicked(f))
    frame_canvas.update_idletasks()
    canvas_saved_games.config(scrollregion=canvas_saved_games.bbox("all"))

window = tk.Tk()
window.title("Menu")
window.geometry("450x800")

window.columnconfigure(0, minsize= 180)
window.columnconfigure(1, minsize= 270)

bild_close_menu = tk.PhotoImage(file="close_menu.png")
bild_shader = tk.PhotoImage(file="shader.png")

bild_menu = tk.PhotoImage(file="Menu.png")
button_menu = tk.Button(window, image= bild_menu, command = show_menu, borderwidth=0)
button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "nw")

mainframe = tk.Frame(window)
mainframe.grid(row = 1, column = 0)

label = tk.Label(mainframe, text = "TEST")
label.grid(row = 0, column = 0)

window.mainloop()