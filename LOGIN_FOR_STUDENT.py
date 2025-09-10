import tkinter as tk
from PIL import Image, ImageTk
import pypyodbc as obdc
import tkinter.messagebox
from tkinter import Toplevel
import student

class LOGIN_FOR_STUDENT:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1000x680")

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
        self.background_image = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\login_BACKGROUND.png")
        self.background_image = self.background_image.resize((1000, 680))
        self.photoimg3 = ImageTk.PhotoImage(self.background_image)
        self.background_label = tk.Label(self.root, image=self.photoimg3)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Username Entry
        self.username_entry = tk.Entry(self.root, font=("Helvetica", 12), bd=1)
        self.username_entry.place(x=327, y=258, width=265, height=46)

        # Password Entry
        self.password_entry = tk.Entry(self.root, show="*", font=("Helvetica", 12), bd=1)
        self.password_entry.place(x=329, y=363, width=265, height=46)

        # Sign In Button
        self.signin_img = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\login_for_login_page.png")
        self.signin_img = self.signin_img.resize((360, 70))
        self.photoimg_signin_button = ImageTk.PhotoImage(self.signin_img)
        self.signin_button = tk.Button(self.background_label, image=self.photoimg_signin_button, command=self.login, borderwidth=0, cursor="hand2", bg="white")
        self.signin_button.place(x=310, y=450, width=360, height=70)

        # Back Button
        self.back_img = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\BACK_FOR_LOGIN.png")
        self.back_img = self.back_img.resize((60, 30))
        self.photoimg_back_button = ImageTk.PhotoImage(self.back_img)
        self.back_button = tk.Button(self.background_label, image=self.photoimg_back_button, command=self.back, borderwidth=0, cursor="hand2", bg="white")
        self.back_button.place(x=5, y=10, width=60, height=30)

    def login(self):
        username = self.username_entry.get()
        self.cursor.execute("SELECT STU_ID FROM [JMANG].[dbo].[STU_PASSWORD] WHERE STU_ID = ?", (username,))

        row = self.cursor.fetchone()

        if row:
            self.open_student_page()  # Open student page if login is successful
        else:
            tkinter.messagebox.showerror("Error", "Invalid username")

    def open_student_page(self):
        self.root.withdraw()
        student_window = tk.Toplevel()
        student_window_obj = student.STUDENT(student_window, self)  # Pass the instance of LOGIN_FOR_STUDENT

    def back(self):
        self.root.withdraw()
        # Add code to handle going back to previous page (if needed)



if __name__ == "__main__":
    root = tk.Tk()
    login_page = LOGIN_FOR_STUDENT(root)
    root.mainloop()
