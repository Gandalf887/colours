from palette import generate_palette
import tkinter as tk

root = tk.Tk()

root.title("Demo")
root.geometry("800x400")

root.grid_rowconfigure(0, weight=1)

colours = generate_palette()
columns = []


for i in range(5):
    root.grid_columnconfigure(i, weight = 1, uniform = "equal_cols")

    col_frame = tk.Frame(root, bg=colours[i], bd=1, relief="sunken")
    col_frame.grid(row=0, column=i, sticky="nsew")

    tk.Label(col_frame, text=f"Colour {i + 1}", bg=colours[i], fg="white", font=("Arial", 12, "bold")).pack(pady=20)

    columns.append(col_frame)

root.mainloop()
