#VIEW_ALL_TEACHERS
import tkinter as tk
import pypyodbc as obdc
import scratch
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import Teacher
import Admin

class DEPARTMENT:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x600+20+20")
        self.root.title("Department")

        img3 = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\DEPARTMENT.png")
        img3 = img3.resize((1200, 600))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_lbl = tk.Label(self.root, image=self.photoimg3)
        bg_lbl.place(x=0, y=0, width=1200, height=600)

        BACK = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\ALL_BACK.png")
        BACK = BACK.resize((110, 95))
        self.photoimg_BACK = ImageTk.PhotoImage(BACK)
        BACK_BUTTON = Button(bg_lbl, image=self.photoimg_BACK,command=self.BACK, borderwidth=0, cursor="hand2",
                                         bg="white")
        BACK_BUTTON.place(x=30, y=425, width=110, height=95)

    def BACK(self):
        self.new_window = Toplevel(self.root)
        self.app = Admin.ADMIN(self.new_window)
        self.root.withdraw()

if __name__ == "__main__":
    root = tk.Tk()
    obj = DEPARTMENT(root)
    root.mainloop()
