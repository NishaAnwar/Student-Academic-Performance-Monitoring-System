import pypyodbc as obdc
import tkinter.messagebox
from tkinter import *
import tkinter as tk
from PIL import Image, ImageTk
import STUDENT_COURSE
import ADMIN_STUDENT_background
import ADMIN_TEACHER
import VIEW_ALL_STUDENTS
import VIEW_ALL_TEACHERS
import DEPARTMENT
import ADMIN_COURSES
import ERD


class ADMIN:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x780+0+0")
        self.root.title("Student Section")

        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_BACKGROUND.png")
        self.photoimg3 = ImageTk.PhotoImage(img3)

        BACKGROUND = Label(self.root, image=self.photoimg3)
        BACKGROUND.place(x=0, y=0, width=1530, height=780)

        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        ERD = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\erd.png")
        ERD = ERD.resize((350, 165))
        self.photoimg_ERD = ImageTk.PhotoImage(ERD)
        ERD = Label(BACKGROUND, image=self.photoimg_ERD)
        ERD.place(x=1115, y=110, width=350, height=165)

    #************************************ ERD BUTTTON **************************************************
        ERD_BUTTON = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\check erd.png")
        ERD_BUTTON = ERD_BUTTON.resize((195, 45))
        self.photoimg_ERD_BUTTON = ImageTk.PhotoImage(ERD_BUTTON)
        ERD_BUTTON = Button(BACKGROUND, image=self.photoimg_ERD_BUTTON, command=self.ERD,borderwidth=0, cursor="hand2", bg="white")
        ERD_BUTTON.place(x=1192, y=180, width=195, height=45)
        # ******************************  ADMIN_DEPARTMENT_BUTTON ************************************************
        ADMIN_DEPARTMENT = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_DEPARTMENT.png")
        ADMIN_DEPARTMENT = ADMIN_DEPARTMENT.resize((140, 30))
        self.photoimg_COURSE_IMG = ImageTk.PhotoImage(ADMIN_DEPARTMENT)
        ADMIN_DEPARTMENT_BUTTON = Button(BACKGROUND, image=self.photoimg_COURSE_IMG,command=self.DEPARTMENT,borderwidth=0, cursor="hand2", bg="white")
        ADMIN_DEPARTMENT_BUTTON.place(x=30, y=425, width=140, height=30)
        # ******************************  ADMIN_ATTENDENCE_BUTTON ************************************************
        # ADMIN_ATTENDENCE = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_ATTENDENCE.png")
        # ADMIN_ATTENDENCE = ADMIN_ATTENDENCE.resize((140, 30))
        # self.photoimg_GRADE = ImageTk.PhotoImage(ADMIN_ATTENDENCE)
        # ADMIN_ATTENDENCE_BUTTON = Button(BACKGROUND, image=self.photoimg_GRADE,  borderwidth=0,cursor="hand2", bg="white")
        # ADMIN_ATTENDENCE_BUTTON.place(x=30, y=425, width=140, height=30)
        # ******************************  ADMIN_COURSE_BUTTON ************************************************
        ADMIN_COURSE = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_COURSE.png")
        ADMIN_COURSE = ADMIN_COURSE.resize((140, 30))
        self.photoimg_ADMIN_COURSE = ImageTk.PhotoImage(ADMIN_COURSE)
        ADMIN_COURSE_BUTTON = Button(BACKGROUND, image=self.photoimg_ADMIN_COURSE,command=self.ADMIN_COURSES,borderwidth=0, cursor="hand2", bg="white")
        ADMIN_COURSE_BUTTON.place(x=30, y=380, width=140, height=30)

        # ******************************  ADMIN_TEACHER_BUTTON ************************************************
        ADMIN_TEACHER = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_TEACHER.png")
        ADMIN_TEACHER = ADMIN_TEACHER.resize((140, 30))
        self.photoimg_ADMIN_TEACHER= ImageTk.PhotoImage(ADMIN_TEACHER)
        ADMIN_TEACHER_BUTTON = Button(BACKGROUND, image=self.photoimg_ADMIN_TEACHER,command=self.ADMIN_TEACHER, borderwidth=0,  cursor="hand2",
                             bg="white")
        ADMIN_TEACHER_BUTTON.place(x=30, y=335, width=140, height=30)
        # ******************************  ADMIN_STUDENT_BUTTON ************************************************
        ADMIN_STUDENT = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_STUDENT.png")
        ADMIN_STUDENT = ADMIN_STUDENT.resize((140, 30))
        self.photoimg_ADMIN_STUDENT= ImageTk.PhotoImage(ADMIN_STUDENT)
        ADMIN_STUDENT_BUTTON = Button(BACKGROUND, image=self.photoimg_ADMIN_STUDENT,command=self.ADMIN_STUDENT, borderwidth=0, cursor="hand2",
                             bg="white")
        ADMIN_STUDENT_BUTTON.place(x=30, y=290, width=140, height=30)

        # ******************************  VIEW_ALLSTUDENTS_BUTTON ************************************************
        VIEW_ALLSTUDENTS_BUTTON = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\all students.png")
        VIEW_ALLSTUDENTS_BUTTON = VIEW_ALLSTUDENTS_BUTTON.resize((140, 30))
        self.photoimg_VIEW_ALLSTUDENTS_BUTTON = ImageTk.PhotoImage(VIEW_ALLSTUDENTS_BUTTON)
        VIEW_ALLSTUDENTS_BUTTON = Button(BACKGROUND, image=self.photoimg_VIEW_ALLSTUDENTS_BUTTON,command=self.VIEW_ALL_STUD, borderwidth=0, cursor="hand2",
                                         bg="white")
        VIEW_ALLSTUDENTS_BUTTON.place(x=30, y=515, width=140, height=30)

        # ******************************  VIEW_ALL_TEACHERS_BUTTON ************************************************
        VIEW_ALL_TEACHERS_BUTTON = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\all teachers.png")
        VIEW_ALL_TEACHERS_BUTTON = VIEW_ALL_TEACHERS_BUTTON.resize((146, 30))
        self.photoimg_VIEW_ALL_TEACHERS_BUTTON = ImageTk.PhotoImage(VIEW_ALL_TEACHERS_BUTTON)
        VIEW_ALL_TEACHERS_BUTTON = Button(BACKGROUND, image=self.photoimg_VIEW_ALL_TEACHERS_BUTTON,command=self.VIEW_ALL_TEACHER, borderwidth=0, cursor="hand2",
                                         bg="white")
        VIEW_ALL_TEACHERS_BUTTON.place(x=30, y=470, width=140, height=30)
        #**************************************************************************
        self.text_teacher_name = tk.Text(self.root, font=('TkDefaultFont', 25))
        self.text_teacher_name.place(x=390, y=185, height=40, width=70)
        self.get_total_students()

        self.tOTAL_TEACHER = tk.Text(self.root, font=('TkDefaultFont', 25))
        self.tOTAL_TEACHER.place(x=820, y=185, height=40, width=70)
        self.get_total_teachers()

    def get_total_students(self):
        self.text_teacher_name.delete('1.0', tk.END)
        self.cursor.execute("SELECT COUNT(DISTINCT STU_ID) FROM [JMANG].[dbo].[ENROLLMENT]")
        count = self.cursor.fetchone()[0]  # Get the first column of the first row
        self.text_teacher_name.insert(tk.END, count)

    def get_total_teachers(self):
        self.tOTAL_TEACHER.delete('1.0', tk.END)
        self.cursor.execute("SELECT COUNT(DISTINCT TEACH_ID) FROM [JMANG].[dbo].[TEACHER]")
        count = self.cursor.fetchone()[0]  # Get the first column of the first row
        self.tOTAL_TEACHER.insert(tk.END, count)

    def CURRENT_COURSES(self):
        self.new_window = tk.Toplevel(self.root)
        self.app = STUDENT_COURSE.StudentInfoApp(self.new_window, username=self.username)

    def ADMIN_STUDENT(self):
        self.new_window = Toplevel(self.root)
        self.app = ADMIN_STUDENT_background.ADMIN_STUDENT_background(self.new_window)

    def ADMIN_TEACHER(self):
        self.new_window = Toplevel(self.root)
        self.app = ADMIN_TEACHER.ADMIN_TEACHER(self.new_window)#

    def ADMIN_COURSES(self):
        self.new_window = Toplevel(self.root)
        self.app = ADMIN_COURSES.ADMIN_COURSE(self.new_window)
        self.root.withdraw()

    def VIEW_ALL_TEACHER(self):
        self.new_window = Toplevel(self.root)
        self.app = VIEW_ALL_TEACHERS.VIEW_ALL_TEACHERS(self.new_window)
        self.root.withdraw()

    def VIEW_ALL_STUD(self):
        self.new_window = Toplevel(self.root)
        self.app = VIEW_ALL_STUDENTS.VIEW_ALL_STUDENTS(self.new_window)
        self.root.withdraw()

    def DEPARTMENT(self):
        self.new_window = Toplevel(self.root)
        self.app = DEPARTMENT.DEPARTMENT(self.new_window)

    def ERD(self):
        self.new_window = Toplevel(self.root)
        self.app = ERD.ERD(self.new_window)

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


if __name__ == "__main__":
    root = tk.Tk()
    login_page = ADMIN(root)
    root.mainloop()




