import tkinter as tk
import os

root = tk.Tk()
root.geometry("400x200")

frame_menu = tk.Frame(root, width = 0, highlightbackground= "black", highlightthickness=2)
frame_menu.grid(row = 0, column = 0, sticky = "nsw")

# label = tk.Label(frame_menu, text="This is a frame", anchor = "e", width = 0)
# label.grid()

label_shader = tk.Label(root)
label_shader.grid(row = 0, column = 2)

frame_menu.columnconfigure(0, weight = 0)
frame_menu.columnconfigure(1, weight = 0)
frame_menu.rowconfigure(0, weight = 0)
frame_menu.rowconfigure(1, weight = 0)
frame_menu.rowconfigure(2, weight = 0)
frame_menu.rowconfigure(3, weight = 1)                 

button_close_menu = tk.Button(frame_menu, command = "close_menu", borderwidth=0, anchor= "w", state = "normal", width = 0)
button_close_menu.grid(row = 0, column = 0, sticky = "nsew")
    

button_new_game = tk.Button(frame_menu, text = "+ Neues Spiel", font=("Arial", 15), anchor= "center", command = "new_game", borderwidth = 0, width = 0)
button_new_game.grid(row = 1, column = 0, sticky = "nsew", columnspan =2)

button_statistik = tk.Button(frame_menu, text = "Statistik", font=("Arial", 15), anchor= "center", command = "statistik", borderwidth = 0, width = 0)
button_statistik.grid(row = 2, column = 0, sticky = "nsew", columnspan =2)

canvas_saved_games = tk.Canvas(frame_menu, width = 0)
canvas_saved_games.grid(row = 3, column = 0, sticky= "nsew")

scrollbar_summary = tk.Scrollbar(frame_menu, command=canvas_saved_games.yview)
scrollbar_summary.grid(row = 3, column = 1, sticky = "ns", pady=5)
canvas_saved_games.configure(yscrollcommand=scrollbar_summary.set)

frame_canvas = tk.Frame(canvas_saved_games)
canvas_saved_games.create_window((0, 0), window=frame_canvas, anchor="nw", width = 0)

frame_canvas.columnconfigure(0, weight= 1)

games = os.listdir(os.path.join("..", "Skatzähler", "saved_games"))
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
                    button_delete = tk.Label(frame)
                    button_delete.grid(row=0, column = 1, rowspan = 2, padx = 3)
                    label_date = tk.Label(frame, text = f"{(games[i].split('.')[0]).split(' ')[0].split('-')[2]}.{(games[i].split('.')[0]).split(' ')[0].split('-')[1]}.{(games[i].split('.')[0]).split(' ')[0].split('-')[0]} {(games[i].split('.')[0]).split(' ')[1].replace('-', ':')}", font=("Arial", 8), anchor = "se")
                    label_date.grid(row = 1, column = 0, sticky = "e")

frame_canvas.update_idletasks()
canvas_saved_games.config(scrollregion=canvas_saved_games.bbox("all"))

root.mainloop()
