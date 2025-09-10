import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pypyodbc as obdc
import Teacher
import LOGIN_FOR_STUDENT
from CREATE_ACCOUNT import CreateAccountWindow
import scratch
from tkinter import Toplevel

class ADMIN_STUDENT_background :
    def __init__(self, root,):
        self.root = root
        self.root.title("Login Page")
        self.root.geometry("1200x750")

        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"   
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        # Background Image
        ADMIN_STUDENT_background = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_STUDENT_background.png")
        ADMIN_STUDENT_background = ADMIN_STUDENT_background.resize((1200, 750))
        self.photoimg_ADMIN_STUDENT_background = ImageTk.PhotoImage(ADMIN_STUDENT_background)
        background_label = tk.Label(self.root, image=self.photoimg_ADMIN_STUDENT_background)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)

        UPDATE_STATUS = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\DELETE_LABEL.png")
        UPDATE_STATUS = UPDATE_STATUS.resize((180, 60))
        self.photoimg_UPDATE_STATUS = ImageTk.PhotoImage(UPDATE_STATUS)
        UPDATE_STATUS = tk.Label(self.root, image=self.photoimg_UPDATE_STATUS)
        UPDATE_STATUS.place(x=30, y=500, width=180, height=60)

        #********************************** DELETE *******************************************
        DELETE = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_STUDENT_DELETE.png")
        DELETE = DELETE.resize((160, 68))
        self.photoimg_DELETE = ImageTk.PhotoImage(DELETE)
        DELETE_BUTTON = tk.Button(background_label, image=self.photoimg_DELETE, command=self.DELETE_STUDENT,borderwidth=0, cursor="hand2", bg="white")
        DELETE_BUTTON.place(x=335, y=575, width=160, height=68)

        INSERT = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADD_STUDENT_BUTTON.png")
        INSERT = INSERT.resize((160, 68))
        self.photoimg_INSERT = ImageTk.PhotoImage(INSERT)
        INSERT = tk.Button(background_label, image=self.photoimg_INSERT, command=self.insert_data, borderwidth=0,
                                cursor="hand2", bg="white")
        INSERT.place(x=995, y=455, width=160, height=68)

        #**************************************************************************************
        self.F_name = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.F_name.place(x=162, y=155, height=50,width=189)

        self.DOB = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.DOB.place(x=162, y=230, height=50,width=188)

        self.L_NAME = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.L_NAME.place(x=520, y=153, height=50,width=196)

        self.PHONE = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.PHONE.place(x=520, y=227, height=50, width=196)

        self.STU_ID = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.STU_ID.place(x=520, y=304, height=50, width=196)

        self.MAIL = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.MAIL.place(x=850, y=155, height=50, width=226)

        self.CNIC = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.CNIC.place(x=850, y=230, height=50, width=226)

        self.SEM = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.SEM.place(x=162, y=305, height=50, width=188)

        self.ADDRESS = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.ADDRESS.place(x=155, y=391, height=50, width=560)

        self.GENDER = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.GENDER.place(x=846, y=378, height=50, width=226)

        self.DEP = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.DEP.place(x=850, y=305, height=50, width=226)

        self.DELETE_STUDENT = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.DELETE_STUDENT.place(x=43, y=575, height=50, width=230)

    def insert_data(self):
        # Get data from entry fields
        F_NAME = self.F_name.get()
        DOB = self.DOB.get()
        L_NAME = self.L_NAME.get()
        PHONE = self.PHONE.get()
        MAIL = self.MAIL.get()
        CNIC = self.CNIC.get()
        STU_ID = self.STU_ID.get()
        SEM = self.SEM.get()
        DEP = self.DEP.get()
        GNDER = self.GENDER.get()
        ADDRESS = self.ADDRESS.get()

        # SQL query to insert student data
        insert_student_query = """
        INSERT INTO [JMANG].[dbo].[Student] ([STU_ID],[SEMES_NO], [DEPT_NAME], [F_NAME], [L_NAME], [DATE_OF_BIRTH], [EMAIL], [GENDER], [CNIC], [PHONE_NO], [H_ADDRESS])
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        self.cursor.execute(insert_student_query,(STU_ID, SEM, DEP, F_NAME, L_NAME, DOB, MAIL, GNDER, CNIC, PHONE, ADDRESS))
        insert_enrollment_query = """
        INSERT INTO [JMANG].[dbo].[ENROLLMENT] ([STU_ID], [COURSE_ID])
        SELECT ?, [COURSE_ID] 
        FROM [JMANG].[dbo].[COURSE]
        WHERE [SEMES_NO] = ?
        """
        self.cursor.execute(insert_enrollment_query, (STU_ID, SEM))
        self.conn.commit()

        tk.messagebox.showinfo("Success", "Student Enrolled successfully!")

    def DELETE_STUDENT(self):
        entered_STU_ID = self.DELETE_STUDENT.get()
        check_query = """
        SELECT COUNT(*) FROM [JMANG].[dbo].[Student] WHERE STU_ID = ?
        """
        self.cursor.execute(check_query, (entered_STU_ID,))
        student_count = self.cursor.fetchone()[0]

        if student_count == 0:
            tk.messagebox.showinfo("Error", "Student not found!")
        else:
            update_query = """
            DELETE FROM [JMANG].[dbo].[ENROLLMENT]
            WHERE [STU_ID] =  ?
            DELETE FROM [JMANG].[dbo].[Student]
            WHERE [STU_ID]=?
            """
            self.cursor.execute(update_query, (entered_STU_ID,entered_STU_ID,))
            self.conn.commit()

            tk.messagebox.showinfo("Success", "Deleted Successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    obj = ADMIN_STUDENT_background(root)