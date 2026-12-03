import tkinter as tk

# root/core widget
root = tk.Tk()

# window config
root.title("Calculator")
root.configure(background= "#D7CCC8")
root.minsize(200,200)
root.maxsize(500, 500)
root.geometry("300x300+50+50")

# labels
tk.Label().pack()

# main/parent window
root.mainloop()


