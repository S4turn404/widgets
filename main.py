import tkinter as tk

window = tk.Tk()

window.title("Tkinter")
window.geometry("400x600")

L = tk.Label(window, text = "Hello", fg = "purple", bg = "pink")
L.pack()

B = tk.Button(window,text = "Click This for a surpise", fg = "black", bg = "white")
B.pack()

E = tk.Entry(window)
E.pack()

window.mainloop()

