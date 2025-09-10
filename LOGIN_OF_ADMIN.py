import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pypyodbc as obdc
import Admin
import LOGIN_FOR_STUDENT
from CREATE_ACCOUNT import CreateAccountWindow
import scratch
from tkinter import Toplevel

class LOGIN_FOR_ADMIN:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Page")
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
        background_image = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\login_BACKGROUND.png")
        background_image = background_image.resize((1000, 680))
        self.photoimg3 = ImageTk.PhotoImage(background_image)
        background_label = tk.Label(self.root, image=self.photoimg3)
        background_label.place(x=0, y=0, relwidth=1, relheight=1)

#******************************** Username ********************************

        self.username_entry = tk.Entry(self.root, font=("Helvetica", 12), bd=1)
        self.username_entry.place(x=327, y=258, width=265, height=46)

#******************************** Password ********************************

        self.password_entry = tk.Entry(self.root, show="*", font=("Helvetica", 12), bd=1)
        self.password_entry.place(x=329, y=363, width=265, height=46)

#******************************** Sign In Button ********************************
        SIGNIN_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\login_for_login_page.png")
        SIGNIN_IMG = SIGNIN_IMG.resize((360, 70))
        self.photoimg_SIGNIN_BUTTON = ImageTk.PhotoImage(SIGNIN_IMG)
        SIGNIN_BUTTON = tk.Button(background_label,image=self.photoimg_SIGNIN_BUTTON,command=self.login,  borderwidth=0, cursor="hand2", bg="white")
        SIGNIN_BUTTON.place(x=310, y=450, width=360, height=70)
#****************************** BACK BUTTON ************************
        BACK_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\BACK_FOR_LOGIN.png")
        BACK_IMG = BACK_IMG.resize((60, 30))
        self.photoimg_BACK_BUTTON = ImageTk.PhotoImage(BACK_IMG)
        BACK_BUTTON = tk.Button(background_label,image=self.photoimg_BACK_BUTTON, command=self.BACK, borderwidth=0, cursor="hand2", bg="white")
        BACK_BUTTON.place(x=5, y=10, width=60, height=30)

    def login(self):
        username = self.username_entry.get()

        if username == "JMANG":
            self.open_student_page()
        else:
            tk.messagebox.showerror("Error", "Invalid username")

    def open_student_page(self):
        self.root.withdraw()
        student_window = tk.Toplevel()
        student_window_obj = Admin.ADMIN(student_window)

    def BACK(self):
        self.login_root = Toplevel()
        self.obj = scratch.FRONT_PAGE(self.login_root)
        self.root.withdraw()

    def submit_account(self):
        # Implement account creation logic here
        messagebox.showinfo("Account Created", "Account created successfully!")



if __name__ == "__main__":
    root = tk.Tk()
    login_page = LOGIN_FOR_ADMIN(root)
    root.mainloop()
