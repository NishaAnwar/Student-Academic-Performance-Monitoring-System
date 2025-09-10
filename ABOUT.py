
from tkinter import*
from PIL import Image, ImageTk

import scratch

class ABOUT:
    def __init__(self, ROOT):
        self.ROOT = ROOT
        self.ROOT.geometry("1530x780+0+0")
        self.ROOT.title("CONTACT INFORMATION ")

        CONTACT_IMAGE = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\About_BACKGROUND.png")
        CONTACT_IMAGE = CONTACT_IMAGE.resize((1530, 810))
        self.photoimg_CONTACT = ImageTk.PhotoImage(CONTACT_IMAGE)

        CONTACT_LABEL = Label(self.ROOT, image=self.photoimg_CONTACT)
        CONTACT_LABEL.place(x=0, y=0, width=1530, height=780)

        BACK_IMG = Image.open(r"C:\Users\ua\Desktop\DB FRONT_END\back button_about.png")
        BACK_IMG = BACK_IMG.resize((50, 30))
        self.photoimg_BACK_BUTTON = ImageTk.PhotoImage(BACK_IMG)
        BACK_BUTTON = Button(CONTACT_LABEL,image=self.photoimg_BACK_BUTTON, command=self.BACK, borderwidth=0, cursor="hand2", bg="white")
        BACK_BUTTON.place(x=39, y=675, width=50, height=30)


    def BACK(self):
        login_root = Toplevel()
        obj = scratch.FRONT_PAGE(
            login_root)
        self.ROOT.withdraw()

if __name__ == "__main__":
        ROOT = Tk()
        obj = ABOUT(ROOT)
        ROOT.mainloop()