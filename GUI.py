
import tkinter as tk
from tkinter import messagebox

def main():
    root = tk. Tk()
    root.title("ATM machine")
    root.configure(background="cyan")
    root.minsize(200, 200)
    root.maxsize(500,500)
    root.geometry("300x300+50+50")
    tk.Label(root, text="Nothing").pack()
    turn_on = tk.Button(root, text="ON")
    turn_on.pack()
    root.mainloop()

main()