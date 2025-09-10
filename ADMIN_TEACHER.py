import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pypyodbc as obdc
import Teacher
from tkinter import Toplevel

class ADMIN_TEACHER :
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
        ADMIN_STUDENT_background = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_TEACHER_BAKGROUND.png")
        ADMIN_STUDENT_background = ADMIN_STUDENT_background.resize((1200, 750))
        self.photoimg_ADMIN_STUDENT_background = ImageTk.PhotoImage(ADMIN_STUDENT_background)
        background_label = tk.Label(self.root, image=self.photoimg_ADMIN_STUDENT_background)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)

        #********************************** DELETE *******************************************
        DELETE = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_STUDENT_DELETE.png")
        DELETE = DELETE.resize((160, 68))
        self.photoimg_DELETE = ImageTk.PhotoImage(DELETE)
        DELETE_BUTTON = tk.Button(background_label, image=self.photoimg_DELETE, command=self.DELETE_TEACHER,
                                borderwidth=0, cursor="hand2", bg="white")
        DELETE_BUTTON.place(x=355, y=545, width=160, height=68)

        INSERT = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\hire_teacher.png")
        INSERT = INSERT.resize((160, 68))
        self.photoimg_INSERT = ImageTk.PhotoImage(INSERT)
        INSERT = tk.Button(background_label, image=self.photoimg_INSERT, command=self.insert_data, borderwidth=0,
                                cursor="hand2", bg="white")
        INSERT.place(x=909, y=375, width=160, height=68)

        #**************************************************************************************
        self.F_name = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.F_name.place(x=178, y=150, height=50,width=189)

        self.DOB = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.DOB.place(x=178, y=223, height=50,width=189)

        self.L_NAME = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.L_NAME.place(x=530, y=148, height=50,width=196)

        self.PHONE = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.PHONE.place(x=530, y=220, height=50, width=196)

        self.MAIL = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.MAIL.place(x=855, y=150, height=50, width=224)

        self.POSITION = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.POSITION.place(x=178, y=296, height=50, width=188)

        self.TEACH_ID = tk.Entry(background_label, font=('TkDefaultFont', 20))
        self.TEACH_ID.place(x=530, y=293, height=50, width=196)

        self.DOH = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.DOH.place(x=855, y=222, height=50, width=224)

        self.DELETE_STUDENT = tk.Entry(self.root, font=('TkDefaultFont', 20))
        self.DELETE_STUDENT.place(x=66, y=556, height=50, width=224)


    def insert_data(self):
        # Get data from entry fields
        F_NAME = self.F_name.get()
        DOB = self.DOB.get()
        L_NAME = self.L_NAME.get()
        PHONE = self.PHONE.get()
        MAIL = self.MAIL.get()
        DOH=self.DOH.get()
        Teach_ID=self.TEACH_ID.get()
        POSITION=self.POSITION.get()

        # SQL query to insert data
        insert_query = """
                INSERT INTO [JMANG].[dbo].[TEACHER] (  
                [TEACH_ID] ,[F_NAME],[L_NAME] ,[EMAIL],[PHONE_NO] ,[DOB],[DOH],[POSITION])
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """

        # Execute the query
        self.cursor.execute(insert_query, (Teach_ID,F_NAME,L_NAME,MAIL,PHONE,DOB,DOH,POSITION))
        self.conn.commit()

        # Display a message to indicate successful insertion
        tk.messagebox.showinfo("Success", "Teacher Hired successfully!")

    def DELETE_TEACHER(self):
        # Get the entered teacher ID to delete
        entered_TEACH_ID = self.DELETE_STUDENT.get()
        check_query = """
        SELECT COUNT(*) FROM [JMANG].[dbo].[TEACHER] WHERE TEACH_ID = ?
        """
        self.cursor.execute(check_query, (entered_TEACH_ID,))
        teacher_count = self.cursor.fetchone()[0]

        if teacher_count == 0:
            tk.messagebox.showinfo("Error", "Teacher not found!\nKindly Recheck the Teacher ID")
        else:
            update_query = """
            UPDATE [JMANG].[dbo].[TEACHER]
            SET POSITION = 'Left'
            WHERE TEACH_ID = ?
            """
            self.cursor.execute(update_query, (entered_TEACH_ID,))
            self.conn.commit()
            tk.messagebox.showinfo("Success", "Teacher Deleted!")


if __name__ == "__main__":
    root = tk.Tk()
    obj = ADMIN_TEACHER(root)
    root.mainloop()