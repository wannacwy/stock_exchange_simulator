import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import simpledialog
import pandas as pd


def load_stocks():
    df = pd.read_csv("data/stocks.csv")
    return df.values.tolist()

def user_stocks():
    df = pd.read_csv("data/portfolio.csv")
    return df.values.tolist()

def gui(sim_window, userdetails, back=None):
    username = userdetails[1]
    phonenumber = userdetails[2]
    uid = userdetails[0]

    # A bigger window, because the table does not fit in 400x300.
    sim_window.geometry("450x420")

    # One frame = one screen.
    # Everything below goes inside the frame, not straight into sim_window,
    # so frame.destroy() removes the whole screen at once.
    frame = tk.Frame(sim_window)
    frame.pack()

    welcome_label = tk.Label(frame, text="Welcome, " + username, font=("Arial", 12))
    welcome_label.pack()

    phone_label = tk.Label(frame, text="Phone: " + phonenumber)
    phone_label.pack()

    cash_label = tk.Label(frame, text="Cash: Rs. 10,000", font=("Arial", 12, "bold"))
    cash_label.pack(pady=5)

    market_label = tk.Label(frame, text="Market")
    market_label.pack()

    # Treeview = a table with columns.
    # show="headings" hides the empty first column Treeview has by default.
    # The columns must be in the same order as in stocks.csv.
    table = ttk.Treeview(frame, columns=("name", "ltp", "high", "low", "open", "qty"), show="headings", height=5)
    table.heading("name", text="Stock")
    table.heading("ltp", text="LTP (Rs.)")
    table.heading("high", text="High")
    table.heading("low", text="Low")
    table.heading("open", text="Open")
    table.heading("qty", text="Qty")
    table.column("name", width=70)
    table.column("ltp", width=70)
    table.column("high", width=70)
    table.column("low", width=70)
    table.column("open", width=70)
    table.column("qty", width=70)
    stocks = load_stocks()
    for stock in stocks:
        table.insert("", "end", values=stock)
    table.pack(pady=5)

    def buy(bdf,df):
        selected = table.focus()   # the row the user clicked on
        if selected == "":
            messagebox.showerror("Error", "Please select a stock first.")
        else:
            stock = table.item(selected)["values"]
            amount = simpledialog.askinteger("Quantity of Shares","Enter the amount of shares",minvalue=1)
            messagebox.showinfo("Buy", "You picked " + str(stock[0]) + " at Rs. " + str(stock[1]))
            if uid in bdf[0]:
                user_index = bdf["uid","qty"].index(uid,stock[0])
                stock_index = df["qty"].index(stock[0])
                userqty = int(bdf["qty"][user_index]) + amount
                totalqty = int(df["qty"][stock_index]) - amount
                
                

                    
                    


    def logout():
        frame.destroy()                  # the whole user screen goes
        sim_window.geometry("400x300")   # back to the start size
        if back is not None:
            back(sim_window)             # e.g. show() from gui.py

    df = load_stocks()
    bdf = user_stocks()
    buy_button = tk.Button(frame, text="Buy", width=15, command=lambda: buy(bdf,df))
    buy_button.pack(pady=5)

    logout_button = tk.Button(frame, text="Logout", width=15, command=logout)
    logout_button.pack(pady=5)
