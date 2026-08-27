import tkinter as tk

from show_menu import show_menu
from get_player_stats import get_all_players_stats

# current players stats
stats, games, plays = get_all_players_stats()

if __name__ == "__main__":
    # create tkinter window
    window = tk.Tk()
    window.title("Skatzähler")
    window.geometry("450x800")
    window.resizable(False, False)

    window.columnconfigure(0, minsize= 180)
    window.columnconfigure(1, minsize= 270)

    # implement main elements
    image_papierkorb = tk.PhotoImage(file = "papierkorb.png")
    image_close_menu = tk.PhotoImage(file="close_menu.png")
    image_shader = tk.PhotoImage(file="shader.png")
    image_menu = tk.PhotoImage(file="menu.png")
    images = [image_shader, image_menu, image_close_menu, image_papierkorb]

    button_menu = tk.Button(window, image= image_menu, command = show_menu, borderwidth=0)
    button_menu.grid(row = 0, column = 0, padx = 2, pady = 2, sticky = "nw")

    mainframe = tk.Frame(window)
    mainframe.grid(row = 1, column = 0)

    # show first page
    show_menu(window, mainframe, button_menu, images, button_close_menu_state = "disabled")

    window.mainloop()