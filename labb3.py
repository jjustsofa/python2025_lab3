from tkinter import *
from PIL import Image, ImageTk
from string import ascii_uppercase, digits
from random import *
import pygame

BLOCK_1 = 5
BLOCK_2 = 4
BLOCK_3 = 4

root = Tk()

def generate(len_key):
    alpha = f'{ascii_uppercase}{digits}'
    st = ''
    for i in range(len_key):
        st += choice(alpha)
    return st

def schet(key_element):
    alpha = f'{ascii_uppercase}0123456789'
    k = 0
    for symbol, weight_of_symbol in enumerate(alpha, 1):
        for i in key_element.replace('-', ''):
            if i.isdigit():
                k += int(i)
            elif weight_of_symbol == i:
                k += symbol
    return k

def generate_key():
    key = ''
    for i in [BLOCK_1, BLOCK_2, BLOCK_3]:
        key_element = generate(i)
        while not (10 <= (schet(key_element) // i) <= 15):
            print(schet(key_element) // i)
            key_element = generate(i)
        key += f'{key_element}-'
    output_label.config(text=f'{key.rstrip('-')}')

root['bg'] = '#f5f5f5'
root.title('Key Generator')
root.wm_attributes('-alpha', 0.8)
root.geometry('900x600')
root.resizable(width=False, height=False)

pygame.mixer.init()
pygame.mixer.music.load("Drake - No Friends In The Industry.mp3")
pygame.mixer.music.play(-1)

bg_image = Image.open("kotik.jpg")
bg_image_resized = bg_image.resize((900, 600))
bg_photo = ImageTk.PhotoImage(bg_image_resized)

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
bg_label.image = bg_photo


title = Label(root,
              text='KEY GENERATOR',
              bg='grey',
              fg='white',
              font=('SF Pro', 42)
              )
title.pack(pady=20)

btn = Button(
    root,
    text="generate",
    bg="white",
    fg="black",
    font=("SF Pro", 14),
    relief="flat",
    activebackground="#f0f0f0",
    activeforeground="grey",
    bd=0,
    command=generate_key
)
btn.configure(height=2, width=20)
btn.pack(pady=100)

output_label = Label(root,
                     text='',
                     bg='grey',
                     fg='white',
                     font=('SF Pro', 26),
                     )
output_label.configure(height=2, width=40)
output_label.pack(pady=20)

root.eval('tk::PlaceWindow . center')
root.mainloop()
