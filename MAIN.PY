from tkinter import *
window = Tk()
window.title("length converter")
window.geometry("400x400")
def convert():
    meters = float(entry.get())
    centimetrs = meters * 100
    label.config(text=f"{centimetrs} cm")
label = Label(window, text="Enter length in meters:")
label.pack()
entry = Entry(window)
entry.pack()
button = Button(window, text="Convert to centimeters", command=convert)
button.pack()
label = Label(window, text="")
label.pack()
window.mainloop()