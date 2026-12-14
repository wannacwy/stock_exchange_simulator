# Stock Exchange Simulator

# gui
import tkinter as tk
import gui.gui as gui


def show():
    # Window creation and windows name.
    sim_window = tk.Tk()
    
    
    sim_window.title("Stock Exchange Simulator")
    sim_window.geometry("560x240")  # width x height (pixels)

    # title in middle
    title = tk.Label(sim_window, text="Welcome to Stock Exchange Simulator", font=("Arial", 16, "bold"))
    title.pack()  # margin

    title = tk.Label(sim_window,text ="Press ENTER to continue or ESC to exit", font=("Arial", 12))
    title.pack(pady=25)

    # lambda create a tiny function that calls key_pressed with two needed parameters.
    sim_window.bind(("<Return>"), lambda event: key_pressed(event, sim_window))
    sim_window.bind(("<Escape>"), lambda event: key_pressed(event, sim_window))

    sim_window.mainloop()

        

    

def key_pressed(event, sim_window):
    if event.keysym == "Return":
        sim_window.destroy()
        gui.screen().show()
        
    elif event.keysym == "Escape":
        sim_window.destroy()

    

    

if __name__ == "__main__":
    
    show()

