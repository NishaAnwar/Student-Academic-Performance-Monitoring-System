import tkinter.messagebox
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import Canvas
import os
import subprocess
import sys
from datetime import datetime
from time import strftime
import scratch

class CONTACT:
    def __init__(self, ROOT):
        self.ROOT = ROOT
        self.ROOT.geometry("1530x780+0+0")
        self.ROOT.title("CONTACT INFORMATION ")

        CONTACT_IMAGE = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\CONTACT_INFO.png")
        CONTACT_IMAGE = CONTACT_IMAGE.resize((1730, 980))
        self.photoimg_CONTACT = ImageTk.PhotoImage(CONTACT_IMAGE)

        CONTACT_LABEL = Label(self.ROOT, image=self.photoimg_CONTACT)
        CONTACT_LABEL.place(x=0, y=0, width=1530, height=780)

        EMAIL_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\EMAIL_BUTTON.png")
        EMAIL_IMG = EMAIL_IMG.resize((280, 90))
        self.photoimg_IMAGE_BUTTON = ImageTk.PhotoImage(EMAIL_IMG)
        EMAIL_BUTTON = Button(CONTACT_LABEL,image=self.photoimg_IMAGE_BUTTON, command=self.SERVER, borderwidth=0, cursor="hand2", bg="white")
        EMAIL_BUTTON.place(x=935, y=350, width=270, height=130)

        BACK_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\BACK_FOR_LOGIN.png")
        BACK_IMG = BACK_IMG.resize((50, 30))
        self.photoimg_BACK_BUTTON = ImageTk.PhotoImage(BACK_IMG)
        BACK_BUTTON = Button(CONTACT_LABEL,image=self.photoimg_BACK_BUTTON, command=self.BACK, borderwidth=0, cursor="hand2", bg="white")
        BACK_BUTTON.place(x=39, y=25, width=50, height=30)

    def SERVER(self):
        result = tkinter.messagebox.showinfo("DBMS", "Server Down😯 \n Our technical team is already on it. Please bear with us.",
                                             parent=self.ROOT)
        if result:
            self.ROOT.withdraw()

    def BACK(self):
        login_root = Toplevel()
        obj = scratch.FRONT_PAGE(
            login_root)


if __name__ == "__main__":
        ROOT = Tk()
        obj = CONTACT(ROOT)
        ROOT.mainloop()