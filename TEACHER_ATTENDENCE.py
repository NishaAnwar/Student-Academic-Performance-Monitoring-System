import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import pypyodbc as obdc
class TEACHER_ATTENDENCE:
    def __init__(self, root, login_instance):
        self.root = root
        self.root.geometry("1000x700")
        self.root.title("Current Courses")
        self.TEACH_ID = login_instance

        img3 = Image.open(r"C:/Users/ua/Desktop/DB FRONT_END/TEACHER_ATTENDENCE_BACKGROUND.png")
        img3 = img3.resize((1000, 720))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        Current_Courses_LABEL = tk.Label(self.root, image=self.photoimg3)
        Current_Courses_LABEL.place(x=0, y=0, width=1000, height=700)

        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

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

        # Create and populate the combobox with course names
        self.combo_box = ttk.Combobox(Current_Courses_LABEL, values=course_names)
        self.combo_box.place(x=40, y=120, width=190, height=40)
        self.combo_box.bind("<<ComboboxSelected>>", self.on_combo_box_select)

        # Buttons
        ABSENT = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\absent maam.png")
        ABSENT = ABSENT.resize((190, 45))
        self.photoimg_ABSENT = ImageTk.PhotoImage(ABSENT)
        self.absent_button = tk.Button(Current_Courses_LABEL,image=self.photoimg_ABSENT, command=self.mark_absent)
        self.absent_button.place(x=40, y=250, width=190, height=45)

        PRESENT = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\present maam.png")
        PRESENT = PRESENT.resize((190, 45))
        self.photoimg_PRESENT = ImageTk.PhotoImage(PRESENT)
        self.present_button = tk.Button(Current_Courses_LABEL,image=self.photoimg_PRESENT, command=self.mark_present)
        self.present_button.place(x=40, y=180, width=190, height=45)

        # Right frame for tree with scroll bar
        right_frame = tk.Frame(Current_Courses_LABEL)
        right_frame.place(x=340, y=120, width=620, height=460)

        # Tree with scroll bar
        self.tree = ttk.Treeview(right_frame, columns=("Reg No.", "Name", "Attendance"), selectmode="browse")
        self.tree.heading('#0', text='Attendance')
        self.tree.heading('#1', text='Reg No.')
        self.tree.heading('#2', text='Name')

        self.tree.column("#0", width=200)
        self.tree.column("#1", width=100)
        self.tree.column("#2", width=250)
        self.tree.pack(side="left", fill="y")

        tree_scroll = ttk.Scrollbar(right_frame, orient="vertical", command=self.tree.yview)
        tree_scroll.place(x=600, y=0, height=460, width=20)

        self.tree.configure(yscrollcommand=tree_scroll.set)

        # Combo box for selecting attendance dates
        self.attendance_dates_combo = ttk.Combobox(Current_Courses_LABEL)
        self.attendance_dates_combo.place(x=40, y=360, width=150, height=20)
        self.populate_attendance_dates_combo()
        self.attendance_dates_combo.bind("<<ComboboxSelected>>", self.on_attendance_date_select)

        # Initial population of tree and attendance dates combo
        selected_course = self.combo_box.get()
        self.populate_tree(selected_course)

        DATE_LABEL = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ENTER_DATE.png")
        DATE_LABEL = DATE_LABEL.resize((100, 50))
        self.photoimg_DATE_LABEL= ImageTk.PhotoImage(DATE_LABEL)

        DATE_LABEL = tk.Label(self.root, image=self.photoimg_DATE_LABEL)
        DATE_LABEL.place(x=40, y=315, width=100, height=30)

        #******************************************************************************************
        self.username_entry = tk.Entry(self.root, font=("Helvetica", 12), bd=1)
        self.username_entry.place(x=40, y=360, width=190, height=46)

    def populate_attendance_dates_combo(self):
        # Query to fetch distinct attendance dates
        self.cursor.execute("SELECT DISTINCT [ATTENDANCE_DATE] FROM [JMANG].[dbo].[ATTENDANCE]")
        attendance_dates = [row[0] for row in self.cursor.fetchall()]
        self.attendance_dates_combo['values'] = attendance_dates

    def on_attendance_date_select(self, event):
        selected_attendance_date = self.attendance_dates_combo.get()
        selected_course = self.combo_box.get()
        self.populate_tree(selected_course, selected_attendance_date)

    def on_combo_box_select(self, event):
        selected_course = self.combo_box.get()
        self.populate_tree(selected_course)

    def populate_tree(self, selected_course, selected_attendance_date=None):
        self.tree.delete(*self.tree.get_children())  # Clear existing data
        if selected_attendance_date:
            self.cursor.execute("""
                SELECT CONCAT(s.F_NAME, ' ', s.L_NAME), s.STU_ID, ast.ATTENDANCE_STATUS
                FROM [JMANG].[dbo].[Student] s 
                JOIN [JMANG].[dbo].[ENROLLMENT] e ON s.STU_ID = e.STU_ID
                JOIN [JMANG].[dbo].[COURSE] c ON e.COURSE_ID = c.COURSE_ID
                LEFT JOIN [JMANG].[dbo].[ATTENDANCE] a ON s.STU_ID = a.STU_ID AND a.COURSE_ID = c.COURSE_ID
                LEFT JOIN [JMANG].[dbo].[ATTENDANCE_STATUS] ast ON a.ATTENDANCE_ID = ast.ATTENDANCE_ID
                WHERE c.COURSE_NAME = ? AND a.ATTENDANCE_DATE = ?
            """, (selected_course, selected_attendance_date))
        else:
            self.cursor.execute("""
                SELECT  s.STU_ID,CONCAT(s.F_NAME, ' ', s.L_NAME), ast.ATTENDANCE_STATUS
                FROM [JMANG].[dbo].[Student] s 
                JOIN [JMANG].[dbo].[ENROLLMENT] e ON s.STU_ID = e.STU_ID
                JOIN [JMANG].[dbo].[COURSE] c ON e.COURSE_ID = c.COURSE_ID
                LEFT JOIN [JMANG].[dbo].[ATTENDANCE] a ON s.STU_ID = a.STU_ID AND a.COURSE_ID = c.COURSE_ID
                LEFT JOIN [JMANG].[dbo].[ATTENDANCE_STATUS] ast ON a.ATTENDANCE_ID = ast.ATTENDANCE_ID
                WHERE c.COURSE_NAME = ?
            """, (selected_course,))
        for row in self.cursor.fetchall():
            attendance_status = "Present" if row[2] else "Absent"
            self.tree.insert('', 'end', text='Attendance', values=(row[0], row[1]))


#********************************** UPDATION **************************************************
    def mark_absent(self):
        selected_item = self.tree.focus()
        if selected_item:
            student_id = self.tree.item(selected_item, "values")[0]
            date = self.username_entry.get()  # Get the date entered by the user
            self.update_attendance(student_id, False, date)  # Mark as absent in the database
            self.tree.item(selected_item, tags=('absent',))
            self.tree.item(selected_item, text="Absent")

    def mark_present(self):
        selected_item = self.tree.focus()
        if selected_item:
            student_id = self.tree.item(selected_item, "values")[0]
            date = self.username_entry.get()  # Get the date entered by the user
            self.update_attendance(student_id, True, date)
            self.tree.item(selected_item, tags=('present',))
            self.tree.item(selected_item, text="Present")

    def update_attendance(self, student_id, is_present, date):
        selected_course = self.combo_box.get()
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


        attendance_value = 'Present' if is_present else 'Absent'

            # Update the attendance status for the student on the given date
        update_query = (
                f"INSERT INTO [JMANG].[dbo].[ATTENDANCE] ([ATTENDANCE_ID], [STU_ID], [COURSE_ID], [ATTENDANCE_DATE]) "
                f"VALUES ((SELECT CAST((COUNT(ATTENDANCE_ID)+1) AS VARCHAR(255)) FROM [JMANG].[dbo].[ATTENDANCE]), ?,(SELECT [COURSE_ID] FROM [JMANG].[dbo].[COURSE] WHERE [COURSE_NAME] =?),  ?) "
                f"INSERT INTO [JMANG].[dbo].[ATTENDANCE_STATUS] ([ATTENDANCE_ID], [ATTENDANCE_STATUS])"
                f"VALUES ((SELECT CAST((COUNT(ATTENDANCE_ID)) AS VARCHAR(255))FROM [JMANG].[dbo].[ATTENDANCE_STATUS]), ?)"
            )
        cursor.execute(update_query, (student_id,selected_course , date, attendance_value))

        # Commit the changes and close the connection
        conn.commit()
        conn.close()