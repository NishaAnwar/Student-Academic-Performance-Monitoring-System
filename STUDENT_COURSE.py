import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import pypyodbc as obdc
class StudentInfoApp:
    def __init__(self, root, username):
        self.root = root
        self.root.geometry("1000x600")
        self.root.title("Current Courses")
        self.username = username
        print(self.username)

        img3 = Image.open("C:/Users/ua/Desktop/DB FRONT_END/CURRENT_COURSE_BACKGROUND.png")
        img3 = img3.resize((1500, 620))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        Current_Courses_LABEL = tk.Label(self.root, image=self.photoimg3)
        Current_Courses_LABEL.place(x=0, y=0, width=1000, height=600)

        self.text_student_names = tk.Text(Current_Courses_LABEL, font=('TkDefaultFont', 15))
        self.text_student_names.place(x=385, y=50, width=200, height=30)

        # Insert username into the text widget
        self.text_student_names.insert(tk.END, f"{self.username}\n")

        # Connect to SQL Server database
        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'Student'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        self.text_teacher_name = tk.Text(self.root, font=('TkDefaultFont', 15))
        self.text_teacher_name.place(x=50, y=170, height=250,width=890)
        self.get_teacher_name(self.username)

    def get_teacher_name(self, selected_student):
        self.text_teacher_name.delete('1.0', tk.END)
        self.cursor.execute("SELECT C.SEMES_NO,C.CREDIT_HRS,E.COURSE_ID,  C.COURSE_NAME FROM [JMANG].[dbo].[Student] S "
                            "JOIN [JMANG].[dbo].[ENROLLMENT] E ON S.STU_ID = E.STU_ID "
                            "JOIN [JMANG].[dbo].[COURSE] C ON E.COURSE_ID = C.COURSE_ID"
                            " WHERE S.STU_ID =?",(selected_student,))
        teacher_names = self.cursor.fetchall()
        self.text_teacher_name.insert(tk.END, "  SEMESTOR     CREDIT_HRS\t\t\t\tCOURSE_ID\t\tCOURSE_DESCRIPTION\n\n")
        for teacher_name in teacher_names:
            display_text = f"       {teacher_name[0]}\t\t{teacher_name[1]}\t\t{teacher_name[2]}\t\t{teacher_name[3]}\n"
            self.text_teacher_name.insert(tk.END, display_text)








