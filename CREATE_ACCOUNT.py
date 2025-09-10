import tkinter as tk
from tkinter import messagebox

class CreateAccountWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Create Account")
        self.root.geometry("800x600")

        # Username
        username_label = tk.Label(self.root, text="Username", font=("Helvetica", 12))
        username_label.place(x=50, y=50)
        self.username_entry = tk.Entry(self.root, font=("Helvetica", 12))
        self.username_entry.place(x=200, y=50)

#******************************** Password ********************************
        password_label = tk.Label(self.root, text="Password", font=("Helvetica", 12))
        password_label.place(x=50, y=100)
        self.password_entry = tk.Entry(self.root, show="*", font=("Helvetica", 12))
        self.password_entry.place(x=200, y=100)

#******************************** Confirm Password ********************************
        confirm_password_label = tk.Label(self.root, text="Confirm Password", font=("Helvetica", 12))
        confirm_password_label.place(x=50, y=150)
        self.confirm_password_entry = tk.Entry(self.root, show="*", font=("Helvetica", 12))
        self.confirm_password_entry.place(x=200, y=150)

#******************************** Contact Number ********************************
        contact_label = tk.Label(self.root, text="Contact Number", font=("Helvetica", 12))
        contact_label.place(x=50, y=200)
        self.contact_entry = tk.Entry(self.root, font=("Helvetica", 12))
        self.contact_entry.place(x=200, y=200)

#******************************** Create Account Button ********************************
        create_account_button = tk.Button(self.root, text="Create Account", command=self.create_account, font=("Helvetica", 12))
        create_account_button.place(x=200, y=250)

    def create_account(self):

        username = self.username_entry.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        contact_number = self.contact_entry.get()


        if not all([username, password, confirm_password, contact_number]):
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match.")
            return


        messagebox.showinfo("Success", "Account created successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    create_account_window = CreateAccountWindow(root)
    root.mainloop()
