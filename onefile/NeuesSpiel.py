import tkinter as tk

entries = []
players = []
order = []
actual = []

# create tkinter window with geometry and title
window = tk.Tk()
window.title("Neues Spiel")
window.geometry("450x800")
#window.resizable(False, False)

def show_menu():
    pass

def create_players_entries():
    entries.clear()
    frame_players.destroy()

    frame_players_new = tk.Frame(mainframe)
    frame_players_new.grid(row=2, column=0, padx = 2, pady = 2, sticky = "nsew", columnspan= 2, rowspan = 5)
    frame_players_new.columnconfigure(0, minsize=100)
    frame_players_new.columnconfigure(1, minsize=345)

    for i in range(int(spinbox_players.get())):
        label_entry_players = tk.Label(frame_players_new, anchor= "w", text = f"Spieler {i+1}:", font=('calibri', 13))
        label_entry_players.grid(row=i, column=0, padx = 2, pady = 2, sticky = "nsew")

        entry_player = tk.Entry(frame_players_new)
        entry_player.grid(row=i, column=1, padx = 2, pady = 2, sticky = "nsew")

        entries.append(entry_player)

def go_on():
    players.clear()
    for entry in entries:
        players.append(entry.get())
        order.append(entry.get())
        actual.append(0)

bild_menu = tk.PhotoImage(file="Menu.png")
button_menu = tk.Button(window, image= bild_menu, command = "show_menu", borderwidth=0)
button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "nw")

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

entry_name = tk.Entry(mainframe)
entry_name.grid(row=0, column=1, padx = 2, pady = 2, sticky = "nsew")

label_entry_players = tk.Label(mainframe, anchor= "w", text = "Spielerzahl", font=('calibri', 13))
label_entry_players.grid(row=1, column=0, padx = 2, pady = 2, sticky = "nsew")

spinbox_players = tk.Spinbox(mainframe, values = [i for i in range(3,6)], wrap= True, command= create_players_entries)
spinbox_players.grid(row=1, column=1, padx = 2, pady = 2, sticky = "nsew")

frame_players = tk.Frame(mainframe)
frame_players.grid(row=2, column=0, padx = 2, pady = 2, sticky = "nsew", columnspan= 2, rowspan = 5)

button_go_on = tk.Button(mainframe, text = "Go on", command = go_on)
button_go_on.grid(row=7, column=1)

create_players_entries()

window.mainloop()