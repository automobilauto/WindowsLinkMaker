from tkinter import *
import os

def file():
	os.system("py file.py")

def folder():
	os.system("py folder.py")

win = Tk()
win.geometry("500x300")
win.title("Create link")

btn = Button(text="Create File", command=file, font=("Arial", 20)).pack(expand=True)

btn = Button(text="Create Folder", command=folder, font=("Arial", 20)).pack(expand=True)

win.mainloop()