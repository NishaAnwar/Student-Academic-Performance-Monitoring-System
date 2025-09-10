
import tkinter as tk
import pypyodbc as obdc
import scratch
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import Teacher

class TEACHER_DETAILS:
    def __init__(self, root,login_instance):
        self.root = root
        self.root.geometry("1530x780+0+0")
        self.root.title("Teacher Section")
        self.TEACH_ID = login_instance


        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\TEACHER_DETAILS.png")
        img3 = img3.resize((1530, 780))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_lbl = tk.Label(self.root, image=self.photoimg3)
        bg_lbl.place(x=0, y=0, width=1530, height=780)

        self.tree = ttk.Treeview(self.root, columns=("COURSE_CODE", "COURSE_DESCRIPTION", "TOTAL_STUDENTS"),
                                 show="headings", selectmode="browse")
        self.tree.heading("COURSE_CODE", text="Course Code")
        self.tree.heading("COURSE_DESCRIPTION", text="Course Description")
        self.tree.heading("TOTAL_STUDENTS", text="Total Students")

        self.tree.column("COURSE_CODE", width=150)
        self.tree.column("COURSE_DESCRIPTION", width=370)
        self.tree.column("TOTAL_STUDENTS", width=120)
        self.tree.place(x=650, y=390, height=270, width=700)

        self.populate_treeview(self.TEACH_ID)

        # ******************************* BACK  **********************************************
        BACK_IMGS = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\TEACHER_DETAILS_BACK.png")
        BACK_IMGS = BACK_IMGS.resize((82, 62))
        self.photoimg_BACKS = ImageTk.PhotoImage(BACK_IMGS)
        BACK_BUTTON = tk.Button(bg_lbl, image=self.photoimg_BACKS, borderwidth=0, command=self.BACK, cursor="hand2",bg="white")
        BACK_BUTTON.place(x=53, y=616, width=82, height=62)


        self.text_teacher_name = tk.Text(self.root, font=('TkDefaultFont', 20))
        self.text_teacher_name.place(x=280, y=190, height=40,width=300)
        self.get_teacher_name(self.TEACH_ID)

        self.text_reg_no = tk.Text(self.root, font=('TkDefaultFont', 20))
        self.text_reg_no.place(x=280, y=240, height=40,width=300)
        self.get_reg_no(self.TEACH_ID)

        self.EMAIL = tk.Text(bg_lbl, font=('TkDefaultFont', 20))
        self.EMAIL.place(x=280, y=290, height=40, width=300)
        self.get_EMAIL(self.TEACH_ID)

        self.DESIGNATION = tk.Text(bg_lbl, font=('TkDefaultFont', 20))
        self.DESIGNATION.place(x=280, y=340, height=40, width=300)
        self.get_DESIGNATION(self.TEACH_ID)

        self.DOH = tk.Text(self.root, font=('TkDefaultFont', 20))
        self.DOH.place(x=280, y=390, height=40, width=300)
        self.get_DOH(self.TEACH_ID)

        self.PHONE = tk.Text(self.root, font=('TkDefaultFont', 20))
        self.PHONE.place(x=280, y=440, height=40, width=300)
        self.get_PHONE(self.TEACH_ID)

        self.DEAPRTMENT = tk.Text(self.root, font=('TkDefaultFont', 20))
        self.DEAPRTMENT.place(x=280, y=494, height=40, width=300)
        self.get_DEPARTMENT(self.TEACH_ID)

    def get_teacher_name(self, selected_student):
        self.text_teacher_name.delete('1.0', tk.END)
        self.cursor.execute("  SELECT CONCAT([F_NAME],' ',[L_NAME]) FROM [JMANG].[dbo].[TEACHER] WHERE [TEACH_ID]= ? ",(selected_student,))
        teacher_names = self.cursor.fetchall()
        for teacher_name in teacher_names:
            self.text_teacher_name.insert(tk.END, f"{teacher_name[0]}\n")

    def get_reg_no(self, selected_student):
        self.text_reg_no.delete('1.0', tk.END)
        self.cursor.execute("  SELECT [TEACH_ID] FROM [JMANG].[dbo].[TEACHER] WHERE [TEACH_ID]= ? ",(selected_student,))
        reg_nos = self.cursor.fetchall()
        for reg_no in reg_nos:
            self.text_reg_no.insert(tk.END, f"{reg_no[0]}\n")

    def get_EMAIL(self, selected_student):
        self.EMAIL.delete('1.0', tk.END)
        self.cursor.execute("  SELECT [EMAIL] FROM [JMANG].[dbo].[TEACHER] WHERE [TEACH_ID]= ? ",(selected_student,))
        emails = self.cursor.fetchall()
        for email in emails:
            self.EMAIL.insert(tk.END, f"{email[0]}\n")

    def get_PHONE(self, selected_student):
        self.PHONE.delete('1.0', tk.END)
        self.cursor.execute(" SELECT [PHONE_NO] FROM [JMANG].[dbo].[TEACHER] WHERE [TEACH_ID]= ? ",(selected_student,))
        phones = self.cursor.fetchall()
        for phone in phones:
            self.PHONE.insert(tk.END, f"{phone[0]}\n")

    def get_DESIGNATION(self, selected_student):
        self.DESIGNATION.delete('1.0', tk.END)
        self.cursor.execute("  SELECT [POSITION] FROM [JMANG].[dbo].[TEACHER] WHERE [TEACH_ID]=?",(selected_student,))
        designations = self.cursor.fetchall()
        for designation in designations:
            self.DESIGNATION.insert(tk.END, f"{designation[0]}\n")

    def get_DOH(self, selected_student):
        self.DOH.delete('1.0', tk.END)
        self.cursor.execute("  SELECT [DOH] FROM [JMANG].[dbo].[TEACHER] WHERE [TEACH_ID]=?",(selected_student,))
        dohs = self.cursor.fetchall()
        for doh in dohs:
            self.DOH.insert(tk.END, f"{doh[0]}\n")

    def get_DEPARTMENT(self, selected_student):
        self.DEAPRTMENT.delete('1.0', tk.END)
        self.cursor.execute(" Select Department_id FROM [JMANG].[dbo].[TEACHER_DEPARTMENT] as d WHERE d.teach_id = ? ",(selected_student,))
        departments = self.cursor.fetchall()
        for department in departments:
            self.DEAPRTMENT.insert(tk.END, f"{department[0]}\n")

    def BACK(self):
        self.login_root = Toplevel()
        self.obj = Teacher.TEACHER(self.login_root)
        self.root.withdraw()
#*******************************************   TREE  **************************************************************************
    def populate_treeview(self, selected_teacher):
        # Fetch data from the database and populate the Treeview
        self.tree.delete(*self.tree.get_children())  # Clear existing data

        # Define the SQL query with a parameter for the selected teacher
        query = """
        SELECT h.COURSE_ID, d.COURSE_NAME, COUNT(dd.STU_ID)
        FROM [JMANG].[dbo].[TEACH_ENROLLMENT] as h
        JOIN [JMANG].[dbo].[COURSE] AS d ON h.COURSE_ID  = d.COURSE_ID
        JOIN [JMANG].[dbo].[ENROLLMENT] AS hn ON d.COURSE_ID = hn.COURSE_ID 
        JOIN [JMANG].[dbo].[Student] as dd ON hn.STU_ID = dd.STU_ID
        WHERE TEACH_ID = ? AND d.SEMES_NO = dd.SEMES_NO
        GROUP BY h.COURSE_ID, d.COURSE_NAME
        """

        # Execute the query with the selected_teacher parameter
        self.cursor.execute(query, (selected_teacher,))
        courses = self.cursor.fetchall()

        # Populate the Treeview with the fetched data
        for course in courses:
            self.tree.insert("", "end", values=(course[0], course[1], course[2]))

# if __name__ == "__main__":
#     root = tk.Tk()
#     obj = TEACHER_DETAILS(root)
#     obj.get_teacher_name(None)
#     obj.get_reg_no(None)
#     obj.get_EMAIL(None)
#     obj.get_DEPARTMENT(None)
#     obj.get_DOH(None)
#     obj.get_DESIGNATION(None)
#     obj.get_PHONE(None)
#
#     root.mainloop()
