from tkinter import *
import math

window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50)
canvas = Canvas(width=200, height=224)
img = PhotoImage(file="tomato.png")
canvas.create_image(102, 114, image=img)
txt = canvas.create_text(102, 130, font=("arial", 30, "bold"), text="00:00", fill="white")
l1 = Label(window, text="Timer", font=("arial", 40, "normal"))
l1.pack()
canvas.pack()

countdown_id = None  # Variable to store the countdown id
paused_timer=0
count = 0  # Variable to store the current countdown time in seconds
reps= 0 

def start_timer():
    global countdown_id,count,reps
    reps+=1
    if reps==1:
        l1.config(text="Timer")
        count = 25 * 60
        countdown_id=window.after(0,count_down)
    if reps==2:
        l1.config(text="Break")
        count=5*60
        countdown_id=window.after(0,count_down)
    if reps==3:
        l1.config(text="Timer")
        count =  25* 60
        countdown_id=window.after(0,count_down)
    if reps==4:
        l1.config(text="long Break")
        count=20*60
        countdown_id=window.after(0,count_down)

    b1.config(state=DISABLED) 

def count_down():
    global count, countdown_id,paused_timer
    min = math.floor(count / 60)
    sec = int(count % 60)
    if min == 0:
        min = "00"
    elif min < 10:
        min = f"0{min}"
    if sec == 0:
        sec = "00"
    elif sec < 10:
        sec = f"0{sec}"
    canvas.itemconfig(txt, text=f"{min}:{sec}")
    if count > 0 and paused_timer == 0:
        count -= 1
        countdown_id = window.after(1000, count_down)

def reset_timer():
    global countdown_id, count,reps
    l1.config(text="Timer")
    countdown_id=None 
    count = 0
    reps=0
    canvas.itemconfig(txt, text="00:00")
    b1.config(state=NORMAL)  # Re-enable the "Start" button
    
def resume_timer():
    global paused_timer
    paused_timer=0
    b3.config(text="Pause",command=Pause_timer)
    count_down()


def Pause_timer():
    global paused_timer
    window.after_cancel(countdown_id)
    paused_timer = 1
    b3.config(text="resume", command=resume_timer)

b1 = Button(window, text="Start", command=start_timer)
b2 = Button(window, text="Reset", command=reset_timer)
b3 = Button(window, text="Pause",command=Pause_timer)

b1.place(x=0, y=300)
b2.place(x=160, y=300)
b3.place(x=110,y=300)





window.mainloop()