import tkinter as tk
from tkinter import ttk
from tkinter import Toplevel, Button, Radiobutton, StringVar, Entry
from PIL import Image, ImageTk
import pypyodbc as obdc
import Teacher

class TEACHER_COURSE_MARKS:
    def __init__(self, root, login_instance):
        self.root = root
        self.root.geometry("1050x720")
        self.root.title("Current Courses")
        self.TEACH_ID= login_instance

        img3 = Image.open("C:/Users/ua/Desktop/DB FRONT_END/TEACHER_MARKKS_BACKGROUND.png")
        img3 = img3.resize((1100, 720))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        Current_Courses_LABEL = tk.Label(self.root, image=self.photoimg3)
        Current_Courses_LABEL.place(x=0, y=0, width=1100, height=700)

        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        # ***************************************** Radio buttons *****************************************


        self.assessment_type_var = StringVar()
        self.quiz1_radio = Radiobutton(Current_Courses_LABEL, variable=self.assessment_type_var, value="QUIZ1")
        self.quiz1_radio.place(x=40, y=155, width=20, height=20)
        self.quiz2_radio = Radiobutton(Current_Courses_LABEL, variable=self.assessment_type_var, value="QUIZ2")
        self.quiz2_radio.place(x=40, y=190, width=20, height=20)
        self.final_radio = Radiobutton(Current_Courses_LABEL, variable=self.assessment_type_var, value="FINAL")
        self.final_radio.place(x=40, y=228, width=20, height=20)
        self.mid_radio = Radiobutton(Current_Courses_LABEL, variable=self.assessment_type_var, value="MID")
        self.mid_radio.place(x=40, y=265, width=20, height=20)
        self.project_radio = Radiobutton(Current_Courses_LABEL, variable=self.assessment_type_var, value="PROJECT")
        self.project_radio.place(x=40, y=305, width=20, height=20)

        # Entry for entering marks
        self.marks_entry = Entry(Current_Courses_LABEL)
        self.marks_entry.place(x=145, y=347, width=184, height=42)
        #**********************************************************************************************

        self.cursor.execute("SELECT [COURSE_ID] FROM [JMANG].[dbo].[TEACH_ENROLLMENT] WHERE [TEACH_ID] = ?",
                            (self.TEACH_ID,))
        course_ids = self.cursor.fetchall()
        course_names = []
        for course_id in course_ids:
            self.cursor.execute("SELECT [COURSE_NAME] FROM [JMANG].[dbo].[COURSE] WHERE [COURSE_ID] = ?",
                                (course_id[0],))
            course_name = self.cursor.fetchone()
            if course_name:
                course_names.append(course_name[0])

        self.combo_box = ttk.Combobox(Current_Courses_LABEL, values=course_names)
        self.combo_box.place(x=30, y=88, width=190, height=40)
        self.combo_box.bind("<<ComboboxSelected>>", self.on_combo_box_select)

 #***************************************** SAVE MARKS BUTTONS ****************************************
        SAVE_IMGS = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\save marks.png")
        SAVE_IMGS = SAVE_IMGS.resize((140, 57))
        self.photoimg_SAVE_IMGS = ImageTk.PhotoImage(SAVE_IMGS)
        self.save_marks_button = Button(Current_Courses_LABEL,image=self.photoimg_SAVE_IMGS, text="Save Marks", command=self.save_marks)
        self.save_marks_button.place(x=20, y=405, width=140, height=55)

#***************************************** TREE *****************************************
        right_frame = tk.Frame(self.root)
        right_frame.place(x=380, y=120, width=630, height=460)

        # Tree with scroll bar
        self.tree = ttk.Treeview(right_frame, columns=("Course Code", "Reg No.", "Name", "Marks","QUIZ_1","QUIZ_2","MID","FINAL","PROJECT"), selectmode="browse")
        self.tree.column("#0", width=0, minwidth=0, stretch=tk.NO)  # Remove the default column
        self.tree.heading('#1', text='Course Code')
        self.tree.heading('#2', text='Reg No.')
        self.tree.heading('#3', text='Name')
        self.tree.heading('#4', text='QUIZ_1')
        self.tree.heading('#5', text='QUIZ_2')
        self.tree.heading('#6', text='MID')
        self.tree.heading('#7', text='FINAL')
        self.tree.heading('#8', text='PROJECT')


        self.tree.column("#1", width=140)
        self.tree.column("#2", width=150)
        self.tree.column("#3", width=210)
        self.tree.column("#4", width=90)
        self.tree.column("#5", width=90)
        self.tree.column("#6", width=90)
        self.tree.column("#7", width=90)
        self.tree.column("#8",width=90)
        self.tree.pack(side="left", fill="y")

        tree_scroll = ttk.Scrollbar(right_frame, orient="vertical", command=self.tree.yview)
        tree_scroll.place(x=610, y=0, height=460, width=20)

        self.tree.configure(yscrollcommand=tree_scroll.set)
        SEL_COURDE = self.combo_box.get()
        print(SEL_COURDE)
        self.populate_tree(SEL_COURDE)

    def on_combo_box_select(self, event):
            selected_course = self.combo_box.get()  # Get the selected course
            print(selected_course)  # Print the selected course (optional)
            self.populate_tree(selected_course)

    def populate_tree(self, selected_course):
            self.tree.delete(*self.tree.get_children())  # Clear existing data in the treeview

            # Connect to the database
            DRIVER_NAME = '{SQL Server}'
            SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
            DATABASE_NAME = 'AREEEJ'
            connection_string = (f"DRIVER={DRIVER_NAME};"
                                 f"SERVER={SERVER_NAME};"
                                 f"DATABASE={DATABASE_NAME};"
                                 f"Trusted_Connection=yes;")
            conn = obdc.connect(connection_string)
            cursor = conn.cursor()

            # Query to fetch student data with course ID
            cursor.execute("""
                SELECT DISTINCT CC.COURSE_ID, EE.STU_ID, CONCAT(SS.F_NAME,'    ',SS.L_NAME),AO.QUIZ_1_OBTAINED_MARKS,AO.QUIZ_2_OBTAINED_MARKS,AO.MID_Obt_marks,AO.Final_Obt_marks,AO.PROJECT_OBTAINED_MARKS
                FROM [JMANG].[dbo].[ENROLLMENT] AS EE
                LEFT JOIN [JMANG].[dbo].[COURSE] CC ON CC.COURSE_ID=EE.COURSE_ID
                LEFT JOIN [JMANG].[dbo].[Student] SS ON SS.STU_ID=EE.STU_ID
                LEFT JOIN [JMANG].[dbo].[ASSESSMENT_OBTAINED] AO ON SS.STU_ID = AO.STU_ID
                WHERE CC.COURSE_NAME=?
            """, (selected_course,))

            # Insert fetched data into the Treeview
            for row in cursor.fetchall():
                self.tree.insert('', 'end', values=(row[0], row[1], row[2], row[3],row[4],row[5],row[6],row[7]))

            conn.close()

    def save_marks(self):

        selected_assessment = self.assessment_type_var.get()
        marks = self.marks_entry.get()
        selected_item = self.tree.focus()
        if selected_item:
            student_id = self.tree.item(selected_item, "values")[1]  # Index 1 is student ID
            self.update_marks(student_id, selected_assessment, marks)  # Update marks in the database

            # Update marks in the treeview
            if selected_assessment == "QUIZ1":
                self.tree.set(selected_item, "#4", marks)
            elif selected_assessment == "QUIZ2":
                self.tree.set(selected_item, "#5", marks)
            elif selected_assessment == "MID":
                self.tree.set(selected_item, "#7", marks)
            elif selected_assessment == "PROJECT":
                self.tree.set(selected_item, "#8", marks)
            elif selected_assessment == "FINAL":
                self.tree.set(selected_item, "#6", marks)


    def update_marks(self, student_id, assessment_type, marks):
        # Connect to the database
        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'
        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        conn = obdc.connect(connection_string)
        cursor = conn.cursor()

        # Define the column name based on the assessment type
        if assessment_type == "QUIZ1":
            column_name = "QUIZ_1_OBTAINED_MARKS"
        elif assessment_type == "QUIZ2":
            column_name = "QUIZ_2_OBTAINED_MARKS"
        elif assessment_type == "MID":
            column_name = "MID_Obt_marks"
        elif assessment_type == "PROJECT":
            column_name = "PROJECT_OBTAINED_MARKS"
        elif assessment_type == "FINAL":
            column_name = "Final_Obt_marks"
        else:
            print("Invalid assessment type.")
            return

        # Update the specified assessment column for the given student
        cursor.execute(
            f"UPDATE [JMANG].[dbo].[ASSESSMENT_OBTAINED] SET [{column_name}] =? WHERE [STU_ID] =?",
            (marks, student_id))
        conn.commit()
        conn.close()






