from palette import generate_palette
import tkinter as tk

# def click():
#     label.config(text = "Click detected")
#
# root = tk.Tk()
# root.title("Test")
#
# label = tk.Label(root, text="Test", font=("Arial", 20))
# label.pack()
#
# button = tk.Button(root, text="Click here", command=click)
# button.pack()
# root.mainloop()

root = tk.Tk()

# def on_click():
#     label.config(text="Clicked")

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

# label = tk.Label(root, text="Clicked")
# label.pack()
#
# button = tk.Button(root, text="Click me", command=on_click)
# button.pack()
#
# #
# # a = container.columnconfigure(0, 2)
# # a.pack()
# #
# # b = container.rowconfigure(1, 2)
# # b.pack()
#
# root.mainloop()
