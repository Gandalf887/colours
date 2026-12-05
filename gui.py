from palette import generate_palette
import tkinter as tk

#Window setup
root = tk.Tk()
root.title("Colours")
root.geometry("800x400")

#Let row 0 stretch to fill the window
root.grid_rowconfigure(0, weight=1)

#Keep references to the widgets so new_palette can recolour them later
columns = []
labels = []

colours = generate_palette()

#Build 5 stripes
for i in range(5):
    #Give each coloumn equal width
    root.grid_columnconfigure(i, weight = 1, uniform = "equal_cols")

    #The coloured stripes themselves
    col_frame = tk.Frame(root, bg=colours[i], bd=1, relief="sunken")
    col_frame.grid(row=0, column=i, sticky="nsew")

    #Labels inside the stripes
    label = tk.Label(col_frame, text=f"Colour {i + 1}", bg=colours[i], fg="white", font=("Arial", 12, "bold"))
    label.pack(pady=20)

    columns.append(col_frame)
    labels.append(label)

def new_palette(event):
    """
    Recolour the existing stripes with a freshly generated palette.

    Called by tkinter whenever space is pressed. It only changes the
    widgets that already exist, so nothing new is created.

    :param event: The key press information tkinter passes to every handler (isn't used here)
    """
    new_colours = generate_palette()
    for frame, label, colour in zip(columns, labels, new_colours):
        frame.config(bg = colour)
        label.config(bg = colour)

#Start the app
root.bind("<space>", new_palette)
root.mainloop()
