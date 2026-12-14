# Stock Exchange Simulator

# gui
import tkinter as tk
from tkinter import messagebox

class screen:
    def __init__(self):
        self.sim_window = None

    def show(self):
        # Window creation and windows name.
        self.sim_window = tk.Tk()
        self.sim_window.title("Stock Exchange Simulator")
        self.sim_window.geometry("360x300")  # width x height (pixels)

        # title in middle
        title = tk.Label(self.sim_window, text="Stock Exchange Simulator", font=("Arial", 16, "bold"))
        title.pack(pady=25)  # margin

        # command = calls a function
        # Tkinter calls it only when Butten is clicked. 
        # if brackets are used, the function is called immediatly.
        login_button = tk.Button(self.sim_window, text="Login", width=15, command=open_login)
        login_button.pack(pady=5)

        register_button = tk.Button(self.sim_window, text="Register", width=15, command=open_register)
        register_button.pack(pady=5)

        # self.sim_window.destroy is Tkinter's own function that closes the window.
        exit_button = tk.Button(self.sim_window, text="Exit", width=15, command=self.sim_window.destroy)
        exit_button.pack(pady=5)

        # Show the window and wait for clicks for loop wont be needed 
        # + using while loop just makes the program more complex for no reason.
        self.sim_window.mainloop()


def __init__(self):
    super().__init__()
    # Later: add username and password entry fields, and a login button.
def open_login(self):
    # Later: login screen, check the username and password and its validity.
    messagebox.showinfo("Login", "Login is coming soon.")


def open_register(self):
    # Later: open the register screen and enable user create a new account.
    messagebox.showinfo("Register", "Register is coming soon.")




if __name__ == "__main__":
    screen().show()

