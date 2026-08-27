import os
from tkinter import messagebox
import csv
import datetime

def on_canvas_configure(event, canvas):
    canvas.configure(scrollregion=canvas.bbox("all"))

def bound_to_mousewheel(event, canvas):
    canvas.bind_all("<MouseWheel>", lambda event = event, canvas = canvas: on_mousewheel(event, canvas))

def unbound_to_mousewheel(event, canvas):
    canvas.unbind_all("<MouseWheel>")

def on_mousewheel(event, canvas):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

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