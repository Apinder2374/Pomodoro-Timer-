from tkinter import *
import math


# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#67C090"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer_running = False
timer = None 

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps, timer_running,timer
    if timer:
        window.after_cancel(timer)
        timer = None
    reps = 0
    timer_running = False
    canvas.itemconfig(timer_text, text = "00:00")
    timer_label.config(text = "Timer", font = (FONT_NAME, 25, "bold"), bg = GREEN, fg = "white")
    tick_label.config(text="")  # clear checkmarks


# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps, timer_running
    if timer_running:  # already running, do nothing
        return
    timer_running = True
    reps += 1
    

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:   # Every 8th session → long break
        count_down(long_break_sec)
        timer_label.config(text="Break", fg=RED)
    elif reps % 2 == 0:  # Even reps (2,4,6) → short break
        count_down(short_break_sec)
        timer_label.config(text="Break", fg=PINK)
    else:               # Odd reps (1,3,5,7) → work session
        count_down(work_sec)
        timer_label.config(text="Work", fg=YELLOW)
    


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    global timer, timer_running
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    canvas.itemconfig(timer_text, text = f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        timer_running = False
        start_timer()
        mark = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            mark += "✓"
            tick_label.config(text = mark)
        

    
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx = 100, pady = 100, bg = GREEN)

canvas = Canvas(width = 200, height = 224, bg = GREEN, highlightthickness = 0)
tomato_img = PhotoImage(file = "/Users/Apinder's PC/OneDrive/Documents/Udemy downloads/pomodoro-start/tomato.png") 
canvas.create_image(100,112, image = tomato_img)
timer_text = canvas.create_text(100, 130, text = "00:00", fill = "white", font = (FONT_NAME, 25, "bold"))

timer_label = Label(text = "Timer", font = (FONT_NAME, 25, "bold"), bg = GREEN, fg = "white")
timer_label.grid(column = 1, row = 0)

button = Button(text = "Start", command = start_timer, highlightthickness = 0)
button.grid(column = 0, row = 2)

button2 = Button(text = "Reset",command = reset_timer, highlightthickness = 0)
button2.grid(column = 2, row = 2)

tick_label = Label(bg = GREEN, fg = RED)
tick_label.grid(column = 1, row = 3)
 
canvas.grid(column = 1, row = 1)






window.mainloop()