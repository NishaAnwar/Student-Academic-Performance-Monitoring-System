import pypyodbc as obdc
import tkinter.messagebox
from tkinter import *
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import font
import os
import subprocess
import scratch
import GRADES
from datetime import datetime
from time import strftime
import STUDENT_COURSE


class STUDENT:
    def __init__(self, root,login_instance):
        self.root = root
        self.root.geometry("1530x780+0+0")
        self.root.title("Student Section")

        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\STUDENT_PORTAL.png")
        self.photoimg3 = ImageTk.PhotoImage(img3)

        BACKGROUND = Label(self.root, image=self.photoimg3)
        BACKGROUND.place(x=0, y=0, width=1530, height=780)

        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'Student'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        # Create Text widgets for displaying student names
        self.username = login_instance.username_entry.get()
        name=self.username
        print(name)

        # Create Text widgets for displaying student names
        self.text_student_names = tk.Text(BACKGROUND, font=('TkDefaultFont', 24))
        self.text_student_names.place(x=235, y=360, width=330, height=60)

        # Insert username into the text widget
        self.text_student_names.insert(tk.END, f"{self.username}\n")

        # ******************************  COURSE_BUTTON ************************************************
        COURSE_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\COURRENT_COURSES_BUTTON.png")
        COURSE_IMG = COURSE_IMG.resize((505, 60))
        self.photoimg_COURSE_IMG = ImageTk.PhotoImage(COURSE_IMG)
        COURSE_BUTTON = Button(BACKGROUND, image=self.photoimg_COURSE_IMG, command=self.CURRENT_COURSES,
                               borderwidth=0, cursor="hand2", bg="white")
        COURSE_BUTTON.place(x=230, y=485, width=505, height=60)

        # ******************************  GRADE_BUTTON ************************************************
        GRADE_BUTTON_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\Grade.png")
        GRADE_BUTTON_IMG = GRADE_BUTTON_IMG.resize((330, 60))
        self.photoimg_GRADE = ImageTk.PhotoImage(GRADE_BUTTON_IMG)
        GRADE_BUTTON = Button(BACKGROUND, image=self.photoimg_GRADE, command=self.GRADES, borderwidth=0,
                              cursor="hand2", bg="white")
        GRADE_BUTTON.place(x=230, y=610, width=330, height=60)
        # ******************************  ANNOUNCEMET_BUTTON ************************************************
        ANNOUNCEMET_BUTTON_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\announcement.png")
        ANNOUNCEMET_BUTTON_IMG = ANNOUNCEMET_BUTTON_IMG.resize((450, 60))
        self.photoimg_ANNOUNCEMET_BUTTON = ImageTk.PhotoImage(ANNOUNCEMET_BUTTON_IMG)
        ANNOUNCEMET_BUTTON = Button(BACKGROUND, image=self.photoimg_ANNOUNCEMET_BUTTON, command=self.ANNOUNCEMENETS,
                                    borderwidth=0, cursor="hand2", bg="white")
        ANNOUNCEMET_BUTTON.place(x=230, y=545, width=450, height=60)

        # ******************************  BACK_BUTTON ************************************************
        BACK_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\studemnt_portal_back_button.png")
        BACK_IMG = BACK_IMG.resize((65, 65))
        self.photoimg_BACK = ImageTk.PhotoImage(BACK_IMG)
        BACK_BUTTON = Button(BACKGROUND, image=self.photoimg_BACK, borderwidth=0, command=self.BACK, cursor="hand2",
                             bg="white")
        BACK_BUTTON.place(x=37, y=31, width=65, height=65)

    def BACK(self):
        self.login_root = Toplevel()
        self.obj = scratch.FRONT_PAGE(self.login_root)
        self.root.withdraw()

    def CURRENT_COURSES(self):
        self.new_window = tk.Toplevel(self.root)
        self.app = STUDENT_COURSE.StudentInfoApp(self.new_window, username=self.username)

    def GRADES(self):
        self.new_window = Toplevel(self.root)
        self.app = GRADES.GRADE(self.new_window,username=self.username)

    def ANNOUNCEMENETS(self):
        result = tkinter.messagebox.showinfo("DBMS","Currently, there are no announcements to display.\nPlease check back later for updates!",
                                             parent=self.root)
        if result:
            result.destroy()

    def get_student_names(self):
        # Fetch student names from the database
        self.cursor.execute("SELECT [First Name], [Last Name] FROM [Student].[dbo].[Student] WHERE [First Name] = 'Areej' ")
        student_data = self.cursor.fetchall()
        student_names = [f"{first_name} {last_name}" for first_name, last_name in student_data]
        return student_names

    def fetch_and_populate_student_names(self):
        # Fetch student names from the database
        student_names = self.get_student_names()

        # Insert student names into the Text widget
        for student_name in student_names:
            self.text_student_names.insert(END, f"{student_name}\n")



