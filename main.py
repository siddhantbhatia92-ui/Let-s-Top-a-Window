import tkinter as tk
window = tk.Tk()
window.title("Window")
window.geometry("400x400")
l = tk.Label(window, text = "Sid")
l.pack()

window2 = tk.Toplevel()
window2.title("Toplevel")
window2.geometry("200x180")


window.mainloop()
