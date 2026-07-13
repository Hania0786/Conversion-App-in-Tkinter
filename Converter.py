from tkinter import *

window = Tk()
window.title("Inches to cm Converter")
window.geometry("400x400")

Label(window, text="Enter a number in inches:").pack()

entry = Entry(window, width=30)
entry.pack()

result = Label(window, text="")
result.pack()

def convert():
    cm = float(entry.get()) * 2.54
    result.config(text="Centimeters: " + str(cm))

Button(window, text="Convert", command=convert).pack()

window.mainloop()