# Stock Exchange Simulator

# gui
import tkinter as tk
from tkinter import messagebox
import pandas as pd
import gui.user_gui as user_gui
# "as" gives the classes new names here, because login_details
# already uses the name User for the typed username.
from models.account import User as UserAccount, Admin as AdminAccount


class login_register_gui():
    def __init__(self):
        self.User = None
        self.Password = None

    def accounts(self):
        df = pd.read_csv("data/accounts.csv", dtype=str)
        file = df.to_dict(orient='list')
        return df, file;


    def login_details(self):
        User = self.User.get()
        Password = self.Password.get()
        if User == "" or Password == "":
            messagebox.showerror("Error", "Please fill in both fields.")
        else:
            file = self.accounts()[1]
            if User.lower() in file["username"]:
                index = file["username"].index(User.lower())
                if Password == file["password"][index]:
                    messagebox.showinfo("Login Successful", "Welcome, " + User + "!")
                    
                    # The if only picks WHICH object to make.
                    if file["role"][index] == "user":
                        account = UserAccount(file["uid"][index], file["username"][index], file["phone"][index])
                    else:
                        account = AdminAccount(file["uid"][index], file["username"][index], file["phone"][index])
                    # Polymorphism: same call, User and Admin each do their own thing.
                    account.open_screen(self)
                else:
                    messagebox.showinfo("Error", "Incorrect password.")


    def register_user(self):
        new_user = self.New_user.get()
        new_phone = self.New_phone.get()
        new_password = self.New_password.get()
        if new_user == "" or new_phone == "" or new_password == "" or len(new_phone) != 10:
            messagebox.showerror("Error", "Please fill in all fields and ensure the phone number is 10 digits.")
        else:
            file = self.accounts()[1]
            df = self.accounts()[0]
            if new_user.lower() in file["username"] or new_phone in file["phone"]:
                messagebox.showerror("Error", "Username/Phone number already exists.")
            else:
                df.loc[len(df)] = [new_user, new_password, "user", new_phone]
                df.to_csv("data/accounts.csv", index=False)
                messagebox.showinfo("Registration Successful", "Account created successfully! You can now log in.")
                
            
                


    def open_login(self, sim_window):
        # Later: login screen, check the username and password and its validity.
        self.sim_window = sim_window
        self.User = tk.Entry(sim_window)
        self.User.pack(pady=5)
        
        self.Password = tk.Entry(sim_window, show="*")
        self.Password.pack(pady=5)

        self.save_button = tk.Button(sim_window, text="Login", command=self.login_details)
        self.exit_button = tk.Button(sim_window, text="Back", command=lambda: (self.User.pack_forget(), self.Password.pack_forget(),self.save_button.pack_forget(), self.exit_button.pack_forget(), show(sim_window)))
        self.save_button.pack(pady=5)
        self.exit_button.pack(pady=5)

        
        
    def open_register(self, sim_window):
        self.New_user = tk.Entry(sim_window)
        self.New_user.pack(pady=5)
        self.New_phone = tk.Entry(sim_window)
        self.New_phone.pack(pady=5)
        self.New_password = tk.Entry(sim_window, show="*")
        self.New_password.pack(pady=5)

        register_button = tk.Button(sim_window, text="Register", command=lambda:(login_register_gui(),self.register_user()))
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

    
        

        


        
