# Stock Exchange Simulator

# gui
import tkinter as tk
from tkinter import messagebox
import pandas as pd


class login_register_gui():
    def __init__(self):
        self.User = None
        self.Password = None
        self.df = pd.read_csv("data/accounts.csv", dtype=str)
        self.file = self.df.to_dict(orient='list')


    def login_details(self):
        User = self.User.get()
        Password = self.Password.get()
        if User == "" or Password == "":
            messagebox.showerror("Error", "Please fill in both fields.")
        else:
            if User in self.file["username"]:
                index = self.file["username"].index(User)
                if Password == self.file["password"][index]:
                    messagebox.showinfo("Login Successful", "Welcome, " + User + "!")
                else:
                    messagebox.showinfo("Error", "Incorrect password.")


    def register_user(self):
        new_user = self.New_user.get()
        new_phone = self.New_phone.get()
        new_password = self.New_password.get()
        if new_user == "" or new_phone == "" or new_password == "" or len(new_phone) != 10:
            messagebox.showerror("Error", "Please fill in all fields and ensure the phone number is 10 digits.")
        else:
            if new_user in self.file["username"] or new_phone in self.file["phone"]:
                messagebox.showerror("Error", "Username/Phone number already exists.")
            else:
                self.df.loc[len(self.df)] = [new_user, new_password, "user", new_phone]
                self.df.to_csv("data/accounts.csv", index=False)
                messagebox.showinfo("Registration Successful", "Account created successfully!")
                
            
            

                


    def open_login(self, sim_window):
        # Later: login screen, check the username and password and its validity.
        
        self.User = tk.Entry(sim_window)
        self.User.pack(pady=5)
        
        self.Password = tk.Entry(sim_window, show="*")
        self.Password.pack(pady=5)

        save_button = tk.Button(sim_window, text="Login", command=self.login_details)
        exit_button = tk.Button(sim_window, text="Back", command=lambda: (self.User.pack_forget(), self.Password.pack_forget(),save_button.pack_forget(), exit_button.pack_forget(), show(sim_window)))
        save_button.pack(pady=5)
        exit_button.pack(pady=5)

        
        
    def open_register(self, sim_window):
        self.New_user = tk.Entry(sim_window)
        self.New_user.pack(pady=5)
        self.New_phone = tk.Entry(sim_window)
        self.New_phone.pack(pady=5)
        self.New_password = tk.Entry(sim_window, show="*")
        self.New_password.pack(pady=5)

        register_button = tk.Button(sim_window, text="Register", command=lambda:(self.register_user()))
        exit_button = tk.Button(sim_window, text="Back", command=lambda: (self.New_user.pack_forget(), self.New_phone.pack_forget(), self.New_password.pack_forget(), register_button.pack_forget(), exit_button.pack_forget(), show(sim_window)))
        register_button.pack(pady=5)
        exit_button.pack(pady=5)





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

    
        

        


        
