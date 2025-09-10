import tkinter as tk
import pypyodbc as obdc
import scratch
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import Teacher
import Admin
class VIEW_ALL_STUDENTS:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x780+0+0")
        self.root.title("Teacher Section")


        DRIVER_NAME = '{SQL Server}'
        SERVER_NAME = 'DESKTOP-4R9T5DH\\SQLEXPRESS'
        DATABASE_NAME = 'JMANG'

        connection_string = (f"DRIVER={DRIVER_NAME};"
                             f"SERVER={SERVER_NAME};"
                             f"DATABASE={DATABASE_NAME};"
                             f"Trusted_Connection=yes;")
        self.conn = obdc.connect(connection_string)
        self.cursor = self.conn.cursor()

        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\VIEW_ALL_STUDENTS.png")
        img3 = img3.resize((1530, 780))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_lbl = tk.Label(self.root, image=self.photoimg3)
        bg_lbl.place(x=0, y=0, width=1530, height=780)

        self.tree = ttk.Treeview(self.root, columns=("Reg No.", "Name", "Department","SEMESTER", "Email","PHONE_NO"),
                                 show="headings", selectmode="browse")
        self.tree.heading("Reg No.", text="Reg No.")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Department", text="Department")
        self.tree.heading("SEMESTER", text="SEMESTER")
        self.tree.heading("Email", text="Email")
        self.tree.heading("PHONE_NO", text="PHONE_NO")


        self.tree.column("Reg No.", width=10)
        self.tree.column("Name", width=50)
        self.tree.column("Department", width=50)
        self.tree.column("SEMESTER", width=20)
        self.tree.column("Email", width=120)
        self.tree.column("PHONE_NO", width=80)

        self.tree.place(x=310, y=200, height=510, width=910)

        # Call the method to populate the Treeview
        self.populate_treeview()

        BACK = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ALL_BACK.png")
        BACK = BACK.resize((80, 40))
        self.photoimg_BACK = ImageTk.PhotoImage(BACK)
        BACK_BUTTON = Button(bg_lbl, image=self.photoimg_BACK,command=self.BACK, borderwidth=0, cursor="hand2",
                                         bg="white")
        BACK_BUTTON.place(x=30, y=90, width=80, height=40)

    #*******************************************   TREE  **************************************************************************
    def populate_treeview(self):
        # Fetch data from the database and populate the Treeview
        self.tree.delete(*self.tree.get_children())  # Clear existing data

        # Define the SQL query
        query = """
            SELECT [STU_ID], CONCAT('  ',[F_NAME], '   ', [L_NAME]), [DEPT_NAME],CONCAT('\t',[SEMES_NO]), [EMAIL],CONCAT('\t',[PHONE_NO])
            FROM [JMANG].[dbo].[Student]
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
    obj = VIEW_ALL_STUDENTS(root)


    root.mainloop()
