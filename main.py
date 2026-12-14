# Stock Exchange Simulator

# gui
import tkinter as tk

def show():
    # Window creation and windows name.
    sim_window = tk.Tk()
    sim_window.title("Stock Exchange Simulator")
    sim_window.geometry("1920x1080")  # width x height (pixels)

    # title in middle
    title = tk.Label(sim_window, text="Welcome to Stock Exchange Simulator", font=("Arial", 16, "bold"))
    title.pack(pady=25)  # margin

    title = tk.Label(sim_window,text ="Press ENTER to continue", font=("Arial", 16, "bold"))
    title.pack(pady=25)  

    sim_window.mainloop()



if __name__ == "__main__":
    show()

