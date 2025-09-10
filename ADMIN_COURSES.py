#VIEW_ALL_TEACHERS
import tkinter as tk
import pypyodbc as obdc
import scratch
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import Teacher
import Admin

class ADMIN_COURSE:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x780+0+0")
        self.root.title("All Teachers")


        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ADMIN_COURSES.png")
        img3 = img3.resize((1530, 780))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_lbl = tk.Label(self.root, image=self.photoimg3)
        bg_lbl.place(x=0, y=0, width=1530, height=780)

        self.tree = ttk.Treeview(self.root, columns=("Course Id", "Course Description", "CH","Semester", "Email","PHONE_NO"),
                                 show="headings", selectmode="browse")
        self.tree.heading("Course Id", text="Course Id")
        self.tree.heading("Course Description", text="Course Description")
        self.tree.heading("CH", text="CH")
        self.tree.heading("Semester", text="Semester")

        self.tree.column("Course Id", width=120)
        self.tree.column("Course Description", width=300)
        self.tree.column("CH", width=100)
        self.tree.column("Semester", width=200)


        self.tree.place(x=390, y=210, height=470, width=700)

        # Call the method to populate the Treeview
        self.populate_treeview()


        BACK = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ALL_BACK.png")
        BACK = BACK.resize((80, 40))
        self.photoimg_BACK = ImageTk.PhotoImage(BACK)
        BACK_BUTTON = Button(bg_lbl, image=self.photoimg_BACK,command=self.BACK, borderwidth=0, cursor="hand2",
                                         bg="white")
        BACK_BUTTON.place(x=35, y=73, width=80, height=60)

    #*******************************************   TREE  **************************************************************************
    def populate_treeview(self):
        # Fetch data from the database and populate the Treeview
        self.tree.delete(*self.tree.get_children())  # Clear existing data

        # Define the SQL query
        query = """       
            SELECT CONCAT('          ',[COURSE_ID]),CONCAT('      ',[COURSE_NAME]),CONCAT('    ',[CREDIT_HRS]),CONCAT('\t',[SEMES_NO])
            FROM [JMANG].[dbo].[COURSE]
        """

        # Execute the query
        self.cursor.execute(query)
        rows = self.cursor.fetchall()

        # Populate the Treeview with the fetched data
        for row in rows:
            self.tree.insert("", "end", values=row)

    def BACK(self):
        self.new_window = Toplevel(self.root)
        self.app = Admin.ADMIN(self.new_window)
        self.root.withdraw()

if __name__ == "__main__":
    root = tk.Tk()
    obj = ADMIN_COURSE(root)


    root.mainloop()
