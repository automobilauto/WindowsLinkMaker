from tkinter import *
import os
from tkinter import ttk
from tkinter import filedialog

def create(type,link,target,path):
	if type == "":
		print("Not type")
	elif link == "":
		print("Not link")
	elif link == "":
		print("Not target")
	elif path == "":
		print("Not path")
	else:
		os.chdir(path)
		if type == "Hardlink":
			os.system(f'mklink /h "{link}" "{target}"')
		elif type == "None":
			os.system(f'mklink "{link}" "{target}"')
		elif type == "Directorylink":
			os.system(f'mklink /d "{link}" "{target}"')
		elif type == "Junction":
			os.system(f'mklink /j "{link}" "{target}"')

def sel_dir():
	global folder
	folder = filedialog.askdirectory(title="Select folder")
def sel_file():
    global file_path1
    file_path1 = filedialog.askopenfilename(
        title="Select file",
        filetypes=(("All files", "*.*"),)
    )

def create_1():
	create(combo.get(), file_path2.get(), file_path1, folder)
# create("hard", "cmd.exe", "C:\\Windows\\System32\\cmd.exe", "C:\\Users\\Automobil\\Desktop")

win = Tk()
win.geometry("600x400")
win.title("Create link")

options = ["None", "Hardlink", "Directorylink", "Junction"]

label = Label(text="Create link", font=("Arial", 25)).grid(column=0,row=0,padx=50,pady=10)

label1 = Label(text="Select link type : ", font=("Arial", 15)).grid(column=0,row=1,padx=50,pady=10)
# Combobox
combo = ttk.Combobox(win, values=options, font=("Arial", 15))
combo["state"] = "readonly"
combo.current(0)
combo.bind("<<ComboboxSelected>>")
combo.grid(column=1,row=1,padx=50,pady=10)

label2 = Label(win, text="Select folder : ", font=("Arial", 15)).grid(column=0,row=2,padx=50,pady=10)
button = Button(text="Select folder : ", command=sel_dir, font=("Arial", 15)).grid(column=1,row=2,padx=50,pady=10)

label3 = Label(text="Select input : ", font=("Arial", 15)).grid(column=0,row=3,padx=50,pady=10)
button1 = Button(text="Select file : ", command=sel_file, font=("Arial", 15)).grid(column=1,row=3,padx=50,pady=10)

label4 = Label(text="Select output : ", font=("Arial", 15)).grid(column=0,row=4,padx=50,pady=10)
file_path2 = Entry(win, font=("Arial", 15))
file_path2.grid(column=1,row=4,padx=50,pady=10)

btn = Button(text="Create", command=create_1, font=("Arial", 15)).grid(column=0,row=5,padx=50,pady=10)

win.mainloop()