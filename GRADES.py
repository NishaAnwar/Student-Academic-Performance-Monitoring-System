import tkinter as tk
from tkinter import ttk
from tkinter import Toplevel, Button, Text
from PIL import Image, ImageTk
import pypyodbc as obdc
import student

class GRADE:
    def __init__(self, root, username):
        self.root = root
        self.root.geometry("1200x700")
        self.root.title("Student Grades")
        self.username = username

        img3 = Image.open("C:/Users/ua/Desktop/DB FRONT_END/GradE_BACKGROUND.png")
        img3 = img3.resize((1200, 720))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        Current_Courses_LABEL = tk.Label(self.root, image=self.photoimg3)
        Current_Courses_LABEL.place(x=0, y=0, width=1200, height=700)

        # Connect to SQL Server database
        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()
#******************************************************************************
        self.text_widget1 = Text(self.root, font=('TkDefaultFont', 14))
        self.text_widget1.place(x=115, y=85, width=170, height=35)
        self.get_student_name()

        self.text_widget2 = Text(self.root, font=('TkDefaultFont', 14))
        self.text_widget2.place(x=875, y=85, width=170, height=35)
        self.text_widget2.insert(tk.END,self.username)
# ******************************************************************************

        self.tree_frame = tk.Frame(self.root)
        self.tree_frame.place(x=50, y=150, width=1102, height=490)

        style = ttk.Style()
        style.configure("Treeview", rowheight=25, font=('TkDefaultFont', 12))

        self.tree = ttk.Treeview(self.tree_frame, columns=("Semester", "Student Name", "Course Id", "GPA","CH","Grade"), show="headings")
        self.tree.heading('Semester', text='Reg No.')
        self.tree.heading('Student Name', text='Name')
        self.tree.heading('Course Id', text='Course Id')
        self.tree.heading('CH', text='Grade.')
        self.tree.heading('GPA', text='CH.')
        self.tree.heading('Grade', text='GPA')

        self.tree.column('Semester', width=180)
        self.tree.column('Student Name', width=200)
        self.tree.column('Course Id', width=210)
        self.tree.column('Grade', width=170)
        self.tree.column('CH', width=160)
        self.tree.column('GPA', width=160)

        self.tree.pack(side="left", fill="y")

        self.scroll_y = ttk.Scrollbar(self.tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.scroll_y.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=self.scroll_y.set)

        selected_student = self.username
        self.execute_query(selected_student)


    def get_student_name(self):
        self.text_widget1.delete('1.0', tk.END)
        self.cursor.execute(" SELECT CONCAT([F_NAME] ,' ',[L_NAME])"
                            " FROM [JMANG].[dbo].[Student] "
                            "WHERE [STU_ID]= ?",(self.username,))
        teacher_names = self.cursor.fetchall()
        for teacher_name in teacher_names:
            self.text_widget1.insert(tk.END, f"{teacher_name[0]}\n")

    # def show_student_data(self, event):
    #     selected_student = self.username
    #     if selected_student != "Select Student":
    #         self.execute_query(selected_student)

    def execute_query(self, selected_student):
        self.tree.delete(*self.tree.get_children())
        self.cursor.execute("""
            SELECT DISTINCT
                S.STU_ID AS RegistrationID,
                S.[F_NAME]+'  '+[L_NAME] AS FirstName,
                EN.COURSE_ID AS CourseName,
                FN.CREDIT_HRS,
                CASE
                    WHEN GG.Total_Marks > 85 THEN 'A'
                    WHEN GG.Total_Marks > 80 THEN 'A-'
                    WHEN GG.Total_Marks > 75 THEN 'B+'
                    WHEN GG.Total_Marks > 70 THEN 'B'
                    WHEN GG.Total_Marks > 67 THEN 'B-'
                    WHEN GG.Total_Marks > 60 THEN 'C+'
                    WHEN GG.Total_Marks > 55 THEN 'C'
                    WHEN GG.Total_Marks > 50 THEN 'C-'
                    WHEN GG.Total_Marks > 43 THEN 'D'
                    ELSE 'F'
                END AS Grade,
                G.GPA
            FROM
                JMANG.[dbo].[Student] S
            JOIN
                JMANG.[dbo].[ENROLLMENT] EN ON S.STU_ID = EN.STU_ID
            JOIN
                JMANG.[dbo].[COURSE] FN ON EN.COURSE_ID = FN.COURSE_ID 
            JOIN
                JMANG.[dbo].[ASSESSMENT_OBTAINED] GG ON S.STU_ID = GG.STU_ID
            JOIN
                JMANG.[dbo].[GRADE] G ON 
                    CASE
                        WHEN GG.Total_Marks > 85 THEN 'A'
                        WHEN GG.Total_Marks > 80 THEN 'A-'
                        WHEN GG.Total_Marks > 75 THEN 'B+'
                        WHEN GG.Total_Marks > 70 THEN 'B'
                        WHEN GG.Total_Marks > 67 THEN 'B-'
                        WHEN GG.Total_Marks > 60 THEN 'C+'
                        WHEN GG.Total_Marks > 55 THEN 'C'
                        WHEN GG.Total_Marks > 50 THEN 'C-'
                        WHEN GG.Total_Marks > 43 THEN 'D'
                        ELSE 'F'
                    END = G.GRADE
            WHERE
                S.STU_ID = ?
        """, (selected_student,))
        student_data = self.cursor.fetchall()
        for row in student_data:
            self.tree.insert("", "end", values=row)

    # def BACK(self):
    #     self.login_root = Toplevel()
    #     self.obj = student.STUDENT(self.login_root)
    #     self.root.withdraw()


