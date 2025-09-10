import tkinter as tk
import pypyodbc as obdc
import scratch
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import TEACHER_ATTENDENCE
import TEACHER_ASSESSMENT
import TEACHER_DETAILS
class TEACHER:
    def __init__(self, root,login_instance):
        self.root = root
        self.root.geometry("1530x780+0+0")
        self.root.title("Teacher Section")

        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'AREEEJ'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()
        #**************************************************************
        self.TEACH_ID = login_instance.username_entry.get()
        print(self.TEACH_ID)
        # **************************************************************
        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\TEACHER_PORTAL_BACKGROUND.png")
        img3 = img3.resize((1530, 780))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_lbl = tk.Label(self.root, image=self.photoimg3)
        bg_lbl.place(x=0, y=0, width=1530, height=780)
        # ******************************  COURSE_BUTTON ************************************************
        TEACHER_courses_BUTTON = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\TEACHER_courses_BUTTON.png")
        TEACHER_courses_BUTTON = TEACHER_courses_BUTTON.resize((335, 150))
        self.photoimg_TEACHER_courses_BUTTON = ImageTk.PhotoImage(TEACHER_courses_BUTTON)
        TEACHER_courses_BUTTON = tk.Button(bg_lbl, image=self.photoimg_TEACHER_courses_BUTTON,command=self.TEACHER_COURSE_MARKS,  borderwidth=0,
                                           cursor="hand2", bg="white")
        TEACHER_courses_BUTTON.place(x=590, y=351, width=335, height=150)
        # ******************************  GRADE_BUTTON ************************************************
        ATTENDE_BUTTON_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\TEACHER_ATTENDENCE_BUTTTON.png")
        ATTENDE_BUTTON_IMG = ATTENDE_BUTTON_IMG.resize((332, 72))
        self.photoimg_ATTENDE_BUTTON_IMG = ImageTk.PhotoImage(ATTENDE_BUTTON_IMG)
        ATTENDE_BUTTON = tk.Button(bg_lbl, image=self.photoimg_ATTENDE_BUTTON_IMG,command=self.ATTENDENCE, borderwidth=0, cursor="hand2",bg="white")
        ATTENDE_BUTTON.place(x=590, y=636, width=332, height=72)

        # ******************************  TEACHER_DETAILS_BUTTON ************************************************
        TEACHER_DETAILS_BUTTON = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\teacher_announcementt_BUTTON.png")
        TEACHER_DETAILS_BUTTON = TEACHER_DETAILS_BUTTON.resize((335, 72))
        self.photoimg_TEACHER_DETAILS_BUTTON = ImageTk.PhotoImage(TEACHER_DETAILS_BUTTON)
        TEACHER_DETAILS_BUTTON_BUTTON = tk.Button(bg_lbl, image=self.photoimg_TEACHER_DETAILS_BUTTON,command=self.TEACHER_DETAILS_BUTTON,
                                       borderwidth=0, cursor="hand2", bg="white")
        TEACHER_DETAILS_BUTTON_BUTTON.place(x=590, y=533, width=335, height=72)

        # ******************************* BACK  **********************************************
        BACK_IMGS = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\TEACHER_PORTAL_BACK_BUTTON.png")
        BACK_IMGS = BACK_IMGS.resize((55, 50))
        self.photoimg_BACKS = ImageTk.PhotoImage(BACK_IMGS)
        BACK_BUTTON = tk.Button(bg_lbl, image=self.photoimg_BACKS, borderwidth=0, command=self.BACK, cursor="hand2",bg="white")
        BACK_BUTTON.place(x=10, y=150, width=55, height=50)

        # Create Text widgets for displaying teacher names and registration numbers
        self.text_teacher_name = tk.Text(self.root, font=('TkDefaultFont', 20))
        self.text_teacher_name.place(x=490, y=271, height=40,width=180)
        self.get_teacher_name(self.TEACH_ID)

        self.text_reg_no = tk.Text(self.root, font=('TkDefaultFont', 20))
        self.text_reg_no.place(x=970, y=271, height=40,width=150)
        self.text_reg_no.insert(tk.END,f"{self.TEACH_ID}\n")

    def get_teacher_name(self, selected_student):
        self.text_teacher_name.delete('1.0', tk.END)
        self.cursor.execute(
            "SELECT t.[F_NAME], t.[L_NAME] "
            "FROM [JMANG].[dbo].[TEACHER] t "
            "JOIN [JMANG].[dbo].[TEACH_PASSWORD] tp ON t.TEACH_ID = tp.TEACH_ID "
            "WHERE tp.TEACH_ID = ?", (selected_student,))
        teacher_names = self.cursor.fetchall()
        for teacher_name in teacher_names:
            full_name = f"{teacher_name[0]} {teacher_name[1]}"  # Combine first name and last name
            self.text_teacher_name.insert(tk.END, f"{full_name}\n")

    def get_reg_no(self, selected_student):
        self.text_reg_no.delete('1.0', tk.END)
        self.cursor.execute("SELECT DISTINCT [Student_ID] FROM [AREEEJ].[dbo].[Student] WHERE [Student_ID]=2")
        reg_nos = self.cursor.fetchall()
        for reg_no in reg_nos:
            self.text_reg_no.insert(tk.END, f"{reg_no[0]}\n")

    def BACK(self):
        self.login_root = Toplevel()
        self.obj = scratch.FRONT_PAGE(self.login_root)
        self.root.withdraw()

    def TEACHER_DETAILS_BUTTON(self):
        self.login_root = Toplevel()
        self.obj = TEACHER_DETAILS.TEACHER_DETAILS(self.login_root,self.TEACH_ID)

    def ATTENDENCE(self):
        self.login_root = Toplevel()
        self.obj = TEACHER_ATTENDENCE.TEACHER_ATTENDENCE(self.login_root,self.TEACH_ID)


    def TEACHER_COURSE_MARKS(self):
        self.login_root = Toplevel()
        self.obj = TEACHER_ASSESSMENT.TEACHER_COURSE_MARKS(self.login_root,self.TEACH_ID)



