from tkinter import *
from tkinter.ttk import Combobox
import tkinter as window
from PIL import Image, ImageTk
from datetime import datetime
#from ultralytics import YOLO

app = window.Tk()
app.title("Программа")
"""model=YOLO("best.pt")

results=model(source="C:/Users/Pika4ka/Python/Photos/gt", show=True,conf=0.5,save=True)"""

number_count = -1

def update_time():
    current_time = datetime.now().strftime('%H:%M:%S')
    digital_clock_label.config(text=current_time)
    digital_clock_label.after(1000, update_time)

def clicked_run():
    global number_count
    number_count+=1
    number_count_label.config(text=number_count)

#def clicked_stop():

app.geometry('1920x1080')

#Fullscreen
"""app.configure(bg="grey")
app.attributes('-fullscreen', True)"""

#Кнопка запуска
btn_run = Button(app, 
                 text='Старт', 
                 font=("Arial Bold", 35),
                 background="green",
                 width=5,
                 height=1,
                 command=clicked_run
                 )
btn_run.place(x=10,y=10)

#Кнопка остановки
btn_stop = Button(app,
                  text='Стоп',
                  font=("Arial Bold", 35),
                  background="red",
                  width=5,
                  height=1
                  #command=clicked_stop
                  )
btn_stop.place(x=160,y=10)

#Количество бракованых и целых деталей
frame_quantity_breaking = window.Frame(app,
                                 borderwidth=2,
                                 relief=window.SOLID,
                                 width=200,
                                 height=50
                                 )
frame_quantity_breaking.place(relx=0.367,rely=0.0)
frame_quantity_whole = window.Frame(app,
                                 borderwidth=2,
                                 relief=window.SOLID,
                                 width=200,
                                 height=50
                                 )
frame_quantity_whole.place(relx=0.493,rely=0.0)
quantity_breaking = window.Label(frame_quantity_breaking,text="Количество бракованных",font=20)
quantity_breaking.pack()
quantity_whole = window.Label(frame_quantity_whole,text="Количество целых",font=20)
quantity_whole.pack()

frame_quantity_breaking.pack_propagate(False)
frame_quantity_whole.pack_propagate(False)

#Выбор модели
models = Combobox(app)
models['values'] = ("Модель 1", "Модель 2")
models.current(1)
models.get()
#models.place(anchor="ne")
models.place(relx=0.90,rely=0.0)

#История


#Добавление фото на проверку
try:
    img_pil_1,img_pil_2 = Image.open("Photos/non_defective/DSC_2809.jpg").resize((450,400)),Image.open("Photos/non_defective/DSC_2810.jpg").resize((450,400))
except:
    exit()
# Преобразуем изображение в формат Tkinter
img_tk_1,img_tk_2 = ImageTk.PhotoImage(img_pil_1),ImageTk.PhotoImage(img_pil_2)
# Создаем метку для отображения изображения
label_image_1,label_image_2 = window.Label(app, image=img_tk_1),window.Label(app, image=img_tk_2)
label_image_1.image,label_image_2.image = img_tk_1,img_tk_2 # Сохраняем ссылку, чтобы изображение не исчезло
#label_image.pack(anchor='s', side='top')
label_image_1.place(relx=0.21,rely=0.13)
label_image_2.place(relx=0.493,rely=0.13)

#Номер детали и время
frame_name_detal = window.Frame(app,
                                 borderwidth=2,
                                 relief=window.SOLID,
                                 width=200,
                                 height=75
                                 )
frame_name_detal.place(relx=0.65,rely=0.6)
name_detal = window.Label(frame_name_detal,text="Деталь №:",font=20)
name_detal.place(relx=0.0,rely=0.05)
number_count_label = window.Label(frame_name_detal,text=number_count,font=20)
number_count_label.place(relx=0.45,rely=0.05)
time_now = window.Label(frame_name_detal,text="Время сейчас:",font=20)
time_now.place(relx=0.0,rely=0.5)
digital_clock_label = window.Label(frame_name_detal, font=('Arial', 12, 'bold'), fg='black')
digital_clock_label.place(relx=0.58,rely=0.5)

frame_name_detal.pack_propagate(False)

update_time()
clicked_run()

app.mainloop()