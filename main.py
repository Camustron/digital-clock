import tkinter as tk
import datetime


#ESTÉTICA
FONT = "Open Sans"
FONTSIZE = 60
FONT_STYLE = "bold"
BG = "black"
FG = "white"


window = tk.Tk()
window.title("Relógio")
window.minsize(500,200)
window.config(bg=BG, padx=10, pady=10)
window.iconbitmap("img.ico")


#FUNÇÕES
def check_screen_size():
    window.update_idletasks()
    width, height = window.winfo_width(), window.winfo_height()

    if width> 1000 and height >500:
        global FONTSIZE
        global FONT
        FONTSIZE = 200
        FONT = "Open Sans"
    else:
        FONTSIZE = 60


def update_time():
    check_screen_size()
    x = datetime.datetime.now()
    label_hour.config(text=f"{x.hour:02}:{x.minute:02}:{x.second:02}", font=(FONT, FONTSIZE, FONT_STYLE), fg=FG, bg=BG)
    window.after(1000, update_time)


#Label
label_hour = tk.Label(text="00:00:00", font=(FONT, FONTSIZE, FONT_STYLE), fg=FG, bg=BG)
label_hour.place(relx=0.5, rely=0.5, anchor="center")
window.after(1000, update_time)


#Button Color Function
def btn_change_color_red():
    global FG
    FG = "red"

def btn_change_color_lime():
    global FG
    FG = "lime"

def btn_change_color_yellow():
    global FG
    FG = "yellow"

def btn_change_color_blue():
    global FG
    FG = "blue"

def btn_change_color_white():
    global FG
    FG = "white"

#Button
btn_1 = tk.Button(padx=7, pady=5, bg="red", borderwidth=0, command=btn_change_color_red)
btn_1.grid(column=1, row=10)

btn_2 = tk.Button(padx=7 ,pady=5, bg="lime", borderwidth=0, command=btn_change_color_lime)
btn_2.grid(column=2, row=10)

btn_3 = tk.Button(padx=7 ,pady=5, bg="yellow", borderwidth=0, command=btn_change_color_yellow)
btn_3.grid(column=3 ,row=10)

btn_4 = tk.Button(padx=7, pady=5, bg="blue", borderwidth=0, command=btn_change_color_blue)
btn_4.grid(column=4,row=10)

btn_5 = tk.Button(padx=7, pady=5, bg="white", borderwidth=0, command=btn_change_color_white)
btn_5.grid(column=5, row=10)



window.mainloop()