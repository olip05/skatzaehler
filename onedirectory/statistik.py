import tkinter as tk

from get_player_stats import get_all_players_stats
from functions import on_canvas_configure, bound_to_mousewheel, unbound_to_mousewheel, set_equal_column_widths, destroy_widgets_in_frame

# design and functionality of statistik page
def statistik(window: tk.Tk, mainframe: tk.Frame, frame_menu: tk.Frame, label_shader: tk.Label, images):
        from show_menu import show_menu
        from main import stats, games, plays

        stats, games, plays = get_all_players_stats(stats)

        # remove old menu elements
        print("opened statistik")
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

        frame_statistik.bind("<Configure>", lambda event, canvas = canvas_statistik: on_canvas_configure(event, canvas))
        canvas_statistik.bind('<Enter>', lambda event, canvas = canvas_statistik: bound_to_mousewheel(event, canvas))
        canvas_statistik.bind('<Leave>', lambda event, canvas = canvas_statistik: unbound_to_mousewheel(event, canvas))
        
        # insert all player stats table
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

        label = tk.Label(frame_footer, anchor= "center", text = f"{plays}", font=('calibri',10), relief = "solid", borderwidth = 2)
        label.grid(row = 0, column = 4, sticky = "nsew")

        label2 = tk.Label(frame_footer, anchor= "center", text = f"{games}", font=('calibri',10), relief = "solid", borderwidth = 2)
        label2.grid(row = 0, column = 2, sticky = "nsew")

        set_equal_column_widths([frame_header, frame_statistik, frame_footer])