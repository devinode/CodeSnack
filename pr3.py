# Temprature Converter

import tkinter as tmp

home = tmp.Tk()
home.geometry("350x200")
home.title("Temprature Converter")
home.iconbitmap("..app_practice/icons/temprature.ico")

def calculate_tmp():
    C = float(C_entry.get())
    farenheit = (C*9/5)+32
    
    result = tmp.Label(home, text=f"Converted Temprature is: {farenheit} ")
    result.grid(row=2, column=2)

# Define widgets
C_label = tmp.Label(home, text="Celcius: ", font=("Times New Roman", 16, "bold"), fg="#000259")
C_label.grid(row=0, column=1, padx=15, pady=15)

C_entry = tmp.Entry(home)
C_entry.grid(row=0, column=2)

F_btn = tmp.Button(home, text="Convert to Farenheit", font=("Arial Black", 12, "bold"), fg="#000259", command=calculate_tmp)
F_btn.grid(row=1, column=2, padx=15, pady=15)

home.mainloop()