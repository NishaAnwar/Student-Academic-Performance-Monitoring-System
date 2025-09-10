
from tkinter import Canvas
import os
import sys
import subprocess
from datetime import datetime
from time import strftime
import tkinter.messagebox
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import student
import Teacher
import LOGIN_OF_ADMIN
import CONTACT
import ABOUT
import LOGIN_FOR_STUDENT
import LOGIN_FOR_TEACHER

class FRONT_PAGE:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x780+0+0")
        self.root.title("University DBMS")

        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\MAIN_BACKGROUND.png")
        img3 = img3.resize((1530, 785))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_lbl = Label(self.root, image=self.photoimg3)
        bg_lbl.place(x=0, y=0, width=1530, height=785)

        STUDENT_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\LOGIN_BUTTON_OF_STUDENT.png")
        STUDENT_IMG = STUDENT_IMG.resize((200, 75))
        self.photoimg_STUDENT_BUTTON = ImageTk.PhotoImage(STUDENT_IMG)
        TEACHER_BUTTON = Button(bg_lbl,image=self.photoimg_STUDENT_BUTTON, command=self.LOGIN_FOR_STUDENT,bg="white",borderwidth=0, cursor="hand2")
        TEACHER_BUTTON.place(x=200, y=720, width=200, height=55)

        TEACHER_IMG = Image.open("C:/Users/ua/Desktop/DB FRONT_END/LOGIN_BUTTON_OF_TEACHER.png")
        TEACHER_IMG = TEACHER_IMG.resize((200, 70))
        self.photoimg_TEACHER_BUTTON = ImageTk.PhotoImage(TEACHER_IMG)
        TEACHER_BUTTON = Button(bg_lbl,image=self.photoimg_TEACHER_BUTTON,bg="white",borderwidth=0, command=self.LOGIN_FOR_TEACHER, cursor="hand2")
        TEACHER_BUTTON.place(x=920, y=720, width=200, height=55)

        ADMIN_IMG = Image.open("C:/Users/ua/Desktop/DB FRONT_END/LOGIN_BUTTON_OF_ADMIN.png")
        ADMIN_IMG = ADMIN_IMG.resize((190, 70))
        self.photoimg4 = ImageTk.PhotoImage(ADMIN_IMG)
        b1 = Button(bg_lbl,image=self.photoimg4, command=self.LOGIN_FOR_ADMIN,bg="white",borderwidth=0, cursor="hand2")
        b1.place(x=1330, y=720, width=190, height=55)

        CONTACT_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\contact.png")
        CONTACT_IMG = CONTACT_IMG.resize((114, 40))
        self.photoimg_contact = ImageTk.PhotoImage(CONTACT_IMG)
        CONTACT_button = Button(bg_lbl,image=self.photoimg_contact, command=self.CONTACT, cursor="hand2")
        CONTACT_button.place(x=1150, y=55, width=120, height=35)

        ABOUT_IMG = Image.open("C:/Users/ua/Desktop/DB FRONT_END/about.png")
        ABOUT_IMG = ABOUT_IMG.resize((114, 33))
        self.photoimg_ABOUT = ImageTk.PhotoImage(ABOUT_IMG)
        ABOUT_BUTTON = Button(bg_lbl,image=self.photoimg_ABOUT,command=self.ABOUT, cursor="hand2")
        ABOUT_BUTTON.place(x=1280, y=55, width=110, height=35)

        EXIT_IMG = Image.open("C:/Users/ua/Desktop/DB FRONT_END/exitm.png")
        EXIT_IMG = EXIT_IMG.resize((114, 30))
        self.photoimg_EXIT = ImageTk.PhotoImage(EXIT_IMG)
        EXIT_BUTTON = Button(bg_lbl,image=self.photoimg_EXIT, command=self.iExit, bg="White", cursor="hand2")
        EXIT_BUTTON.place(x=1400, y=55, width=110, height=35)

    def open_student_interface(self):
        root.destroy()
        self.new_window = Toplevel(self.root)
        self.app = student.STUDENT(self.new_window)

    def LOGIN_FOR_ADMIN(self):
        self.new_window = Toplevel(self.root)
        self.app = LOGIN_OF_ADMIN.LOGIN_FOR_ADMIN(self.new_window)

    def TEACHER(self):
        self.new_window = Toplevel(self.root)
        self.app = Teacher.TEACHER(self.new_window)

    def ABOUT(self):
        self.new_window = Toplevel(self.root)
        self.app = ABOUT.ABOUT(self.new_window)

    def CONTACT(self):
        self.new_window = Toplevel(self.root)
        self.app = CONTACT.CONTACT(self.new_window)

    def LOGIN_FOR_TEACHER(self):
        self.new_window = Toplevel(self.root)
        self.app = LOGIN_FOR_TEACHER.LOGIN_FOR_TEACHER(self.new_window)
    def LOGIN_FOR_STUDENT(self):
        self.new_window = Toplevel(self.root)
        self.app = LOGIN_FOR_STUDENT.LOGIN_FOR_STUDENT(self.new_window)

    def iExit(self):
        self.iExit = tkinter.messagebox.askyesno("DBMS", "Are you sure you want to exit this project", parent=self.root)
        if self.iExit > 0:
            self.root.destroy()
        else:
            return

if __name__ == "__main__":
    root = Tk()
    obj = FRONT_PAGE(root)
    root.mainloop()