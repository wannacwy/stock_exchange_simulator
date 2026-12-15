# Stock Exchange Simulator

# gui
import tkinter as tk
from tkinter import messagebox
import csv
import pandas as pd


class login_register_gui():
    def __init__(self):
        self.User = None
        self.Password = None
        file = pd.read_csv("data/accounts.csv")
        self.file = file.to_dict(orient='list')


    def save_details(self):
        User = str(self.User.get())
        Password = str(self.Password.get())
        if User == "" or Password == "":
            messagebox.showerror("Error", "Please fill in both fields.")
        else:
            if User in self.file["username"]:
                index = self.file["username"].index(User)
                if Password == self.file["password"][index]:
                    messagebox.showinfo("Login Successful", "Welcome, " + User + "!")
                else:
                    messagebox.showinfo("Error", "Incorrect password.")


                


    def open_login(self, sim_window):
        # Later: login screen, check the username and password and its validity.
        
        self.User = tk.Entry(sim_window)
        self.User.pack(pady=5)
        
        self.Password = tk.Entry(sim_window, show="*")
        self.Password.pack(pady=5)

        save_button = tk.Button(sim_window, text="Login", command=self.save_details)
        exit_button = tk.Button(sim_window, text="Back", command=lambda: (self.User.pack_forget(), self.Password.pack_forget(),save_button.pack_forget(), exit_button.pack_forget(), show(sim_window)))
        save_button.pack(pady=5)
        exit_button.pack(pady=5)

        
        
        



    def open_register(self, sim_window):
        # Later: open the register screen and enable user create a new account.
        messagebox.showinfo("Register", "Register is coming soon.")





def launch_window(sim_window=None):
    sim_window = tk.Tk()
    sim_window.title("Stock Exchange Simulator")
    sim_window.geometry("400x300")  # width x height
    sim_window.resizable(False, False)  # disable resizing
    # title in middle
    title = tk.Label(sim_window, text="Stock Exchange Simulator", font=("Arial", 16, "bold"))
    title.pack(pady=25)  # margin



    show(sim_window)

    # Show the window and wait for clicks for loop wont be needed 
    # + using while loop just makes the program more complex for no reason.
       
    sim_window.mainloop()
    return sim_window;

        
        

def show(sim_window):
    
    
    

    

    # command = calls a function
    # Tkinter calls it only when Butten is clicked. 
    # if brackets are used, the function is called immediatly.
    login_button = tk.Button(sim_window, text="Login", width=15, 
                                command=lambda:( login_button.pack_forget(),register_button.pack_forget(),exit_button.pack_forget(),login_register_gui().open_login(sim_window) ))
    login_button.pack(pady=5)

    register_button = tk.Button(sim_window, text="Register", width=15, 
                                command=lambda:( register_button.pack_forget(),login_button.pack_forget(),exit_button.pack_forget(),login_register_gui().open_register(sim_window) ))
    register_button.pack(pady=5)

    # launch_window.destroy is Tkinter's own function that closes the window.
    exit_button = tk.Button(sim_window, text="Exit", width=15, command=sim_window.destroy)
    exit_button.pack(pady=5)

    
        

        


        
