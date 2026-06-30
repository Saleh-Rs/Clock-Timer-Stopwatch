from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import time as tm


# Functions of tab 1

def update_clock():
    current_time = tm.strftime('%H:%M:%S')

    clock_label.config(text=current_time)

    window.after(1000, update_clock)


# Functions of tab 2
remaining_time = 0
initial_time = 0
running = False


def start_timer():
    global remaining_time, running, initial_time
    try:
        hour = int(hour_spinbox.get())
        minute = int(minute_spinbox.get())
        second = int(second_spinbox.get())
    except ValueError:
        messagebox.showerror('خطا', 'فقط عدد وارد کنید')
        return
    remaining_time = hour * 3600 + minute * 60 + second

    initial_time = remaining_time

    running = True

    update_timer()

    resume_button.place_forget()
    stop_button.place(width=90, height=45, x=340, y=120)

    hour_spinbox.config(state='disabled')
    minute_spinbox.config(state='disabled')
    second_spinbox.config(state='disabled')
    stop_button.config(state='normal')
    restart_button.config(state='normal')
    start_button.place_forget()
    reset_button.place(width=90, height=45, x=240, y=149)


def update_timer():
    global remaining_time, running

    if running == True:
        hour = remaining_time // 3600
        minutes = (remaining_time % 3600) // 60
        seconds = remaining_time % 60

        timer_label.config(text=f'{hour:02d}:{minutes:02d}:{seconds:02d}')

        if remaining_time > 0:
            remaining_time -= 1
            window.after(1000, update_timer)
        else:
            running = False
            message_label.config(text='زمان به اتمام رسید')
            restart_button.config(state='disabled')
            stop_button.config(state='disabled')


def stop_timer():
    global running
    running = False

    stop_button.place_forget()

    resume_button.place(width=90, height=45, x=340, y=120)

    start_button.config(state='normal')


def resume_timer():
    global running

    if not running and remaining_time > 0:
        running = True

        resume_button.place_forget()

        stop_button.place(width=90, height=45, x=340, y=120)

        update_timer()

        start_button.config(state='disabled')


def reset_timer():
    global running, remaining_time

    running = False
    remaining_time = 0

    timer_label.config(text='00:00:00')

    stop_button.config(state='disabled')
    restart_button.config(state='disabled')
    hour_spinbox.config(state='normal')
    minute_spinbox.config(state='normal')
    second_spinbox.config(state='normal')
    start_button.config(state='normal')

    reset_button.place_forget()
    start_button.place(width=90, height=45, x=240, y=120)

    resume_button.place_forget()
    stop_button.place(width=90, height=45, x=340, y=120)

    hour_spinbox.delete(0, END)
    hour_spinbox.insert(0, '0')
    minute_spinbox.delete(0, END)
    minute_spinbox.insert(0, '0')
    second_spinbox.delete(0, END)
    second_spinbox.insert(0, '0')


def restart_timer():
    global remaining_time, initial_time, running

    remaining_time = initial_time


def exitt():
    answer = messagebox.askyesno('خروج', 'آیا میخواهید از برنامه خارج شوید؟')
    if answer == True:
        window.destroy()


# Functions of tab 3

def start_stopwatch():
    global start_time, elapsed_time, stopwatch_running

    if not stopwatch_running:
        start_time = tm.time() - elapsed_time
        stopwatch_running = True

        update_stopwatch()
    start_stopwatch_button.place_forget()
    reset_stopwatch_button.place(width=90, height=45, x=245, y=185)


def update_stopwatch():
    global elapsed_time

    if stopwatch_running == True:
        elapsed_time = tm.time() - start_time

    hour = int(elapsed_time // 3600)
    minute = int((elapsed_time % 3600) // 60)
    second = int(elapsed_time % 60)
    millisecond = int((elapsed_time * 1000) % 1000)

    stopwatch_label.config(
        text=f'{hour:02d}:{minute:02d}:{second:02d}.{millisecond:03d}')

    window.after(10, update_stopwatch)


def stop_stopwatch():
    global stopwatch_running
    stopwatch_running = False
    stop_stopwatch_button.config(state='disabled')
    resume_stopwatch_button.config(state='normal')


def resume_stopwatch():
    global start_time, stopwatch_running
    resume_stopwatch_button.config(state='disabled')
    stop_stopwatch_button.config(state='normal')

    if not stopwatch_running:
        start_time = tm.time() - elapsed_time

        stopwatch_running = True

        update_stopwatch()


def reset_stopwatch():
    global stopwatch_running, elapsed_time

    stopwatch_running = False
    elapsed_time = 0

    stopwatch_label.config(text='00:00:00.000')

    reset_stopwatch_button.place_forget()
    start_stopwatch_button.place(width=90, height=45, x=245, y=185)


def create_line(tab):
    Label(tab, bg="#333333").place(width=600, height=7, y=380)
    Label(tab, bg="#333333").place(width=7, height=450, x=15)
    Label(tab, bg="#333333").place(width=7, height=450, x=556)


# Code of built the window
window = Tk()
window.geometry('580x440+400+250')
window.resizable(False, False)
window.title('Clock, Timer & Stopwatch')

notebook = ttk.Notebook(window)
notebook.pack(fill='both', expand=True)

tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)

create_line(tab1)
create_line(tab2)
create_line(tab3)


notebook.add(tab1, text='ساعت')
notebook.add(tab2, text='تایمر')
notebook.add(tab3, text='کرنومتر')


# Codes of tab 1

clock_label = Label(tab1, text='00:00:00', font=('', 60, 'bold'))
clock_label.place(width=400, height=90, x=90, y=110)
update_clock()

exit_button = Button(tab1, text='خروج از برنامه', font=(
    '', 20, 'bold'), bg="#b21313", fg='white', command=exitt)
exit_button.place(width=170, height=50, x=205, y=300)

# Codes of tab 2

hour_label = Label(tab2, text=' : ساعت', font=('', 18, 'bold'))
hour_label.place(width=75, height=40, x=465, y=30)

hour_spinbox = Spinbox(tab2, from_=0, to=23, font=('', 18, 'bold'))
hour_spinbox.place(width=60, height=40, x=400, y=30)

minute_label = Label(tab2, text=' : دقیقه', font=('', 18, 'bold'))
minute_label.place(width=75, height=40, x=285, y=30)

minute_spinbox = Spinbox(tab2, from_=0, to=59, font=('', 18, 'bold'))
minute_spinbox.place(width=60, height=40, x=225, y=30)

second_label = Label(tab2, text=' : ثانیه', font=('', 18, 'bold'))
second_label.place(width=75, height=40, x=105, y=30)

second_spinbox = Spinbox(tab2, from_=0, to=59, font=('', 18, 'bold'))
second_spinbox.place(width=60, height=40, x=45, y=30)

start_button = Button(tab2, text='شروع', font=(
    '', 21, 'bold'), bg="#333333", fg='white', bd=4, command=start_timer)
start_button.place(width=90, height=45, x=240, y=120)

stop_button = Button(tab2, text='توقف', font=(
    '', 21, 'bold'), bg="#333333", fg='white', bd=4, state='disabled', command=stop_timer)
stop_button.place(width=90, height=45, x=340, y=120)

resume_button = Button(tab2, text='ادامه', font=(
    '', 21, 'bold'), bg="#333333", fg='white', bd=4, command=resume_timer)

reset_button = Button(text='بازنشانی', font=(
    '', 19, 'bold'), bg="#333333", fg='white', bd=4, command=reset_timer)

restart_button = Button(tab2, text='شروع مجدد', font=(
    '', 14, 'bold'), bg="#333333", fg='white', bd=4, state='disabled', command=restart_timer)
restart_button.place(width=90, height=45, x=140, y=120)

exit_button = Button(tab2, text='خروج از برنامه', font=(
    '', 16, 'bold'), bg="#b21313", fg='white', command=exitt)
exit_button.place(width=130, height=40, x=35, y=325)

timer_label = Label(tab2, text='00:00:00', font=('', 30, 'bold'))
timer_label.place(width=360, height=40, x=110, y=255)

message_label = Label(tab2, text='', font=('', 25, 'bold'), fg="#b10000")
message_label.place(width=370, height=40, x=100, y=200)

main_exit_button = (window.protocol('WM_DELETE_WINDOW', exitt))

# Codes of tab 3

start_time = 0
elapsed_time = 0
stopwatch_running = False

stopwatch_label = Label(tab3, text='00:00:00.000', font=('', 45, 'bold'))

stopwatch_label.place(width=400, height=90, x=90, y=60)


start_stopwatch_button = Button(tab3, text='شروع', font=(
    '', 21, 'bold'), bg="#333333", fg='white', bd=4, command=start_stopwatch)
start_stopwatch_button.place(width=90, height=45, x=245, y=185)

stop_stopwatch_button = Button(tab3, text='توقف', font=(
    '', 21, 'bold'), bg="#333333", fg='white', bd=4, command=stop_stopwatch)
stop_stopwatch_button.place(width=90, height=45, x=345, y=185)

resume_stopwatch_button = Button(tab3, text='ادامه', font=(
    '', 21, 'bold',), bg="#333333", fg='white', bd=4, state='disabled', command=resume_stopwatch)
resume_stopwatch_button.place(width=90, height=45, x=145, y=185)

reset_stopwatch_button = Button(tab3, text='بازنشانی', font=(
    '', 19, 'bold'), bg="#333333", fg='white', bd=4, command=reset_stopwatch)

exit_button = Button(tab3, text='خروج از برنامه', font=(
    '', 20, 'bold'), bg="#b21313", fg='white', command=exitt)
exit_button.place(width=170, height=50, x=205, y=300)


mainloop()
