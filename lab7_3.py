import tkinter as tk
from tkinter import ttk
import requests
from io import BytesIO
from PIL import Image, ImageTk


URL = "https://cataas.com/cat"


def get_random_cat():

    response = requests.get(URL)

    img_bytes = BytesIO(response.content)
    img_pil = Image.open(img_bytes)
    
    img_pil.thumbnail((600, 400), Image.Resampling.LANCZOS)
    
    return ImageTk.PhotoImage(img_pil)

def update_image():
        img_new = get_random_cat()
        label.config(image=img_new)
        label.image = img_new

root = tk.Tk()
root.title("Генератор случайных котиков")
root.geometry("500x500")

label = ttk.Label(root)
label.pack(pady=10, expand=True)

button = ttk.Button(root, text="Показать нового котика", command=update_image)
button.pack(pady=20)

update_image()

root.mainloop()