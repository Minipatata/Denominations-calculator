import tkinter as tk
from tkinter import messagebox

def calculate_denominations():
    amount=int(entry_amount.get())
    if amount<=0:
        messagebox.showerror("Error","Please enter a valide amount!")
    denominations=[100,50,20,10,5]
    result.delete("1.0",tk.END)
    for note in denominations:
        count=amount//note
        if count>=0:
            result.insert(tk.END,f"${note}:{count}\n")
            amount %=note
window=tk.Tk()
window.title("Denomination calculator")
window.geometry("300x400")
tk.Label(window,text="Denomination calculator").pack(pady=10)
tk.Label(window,text="Enter the amount").pack()
entry_amount=tk.Entry(window)
entry_amount.pack(pady="5")
tk.Button(window,text="Calculate",command= calculate_denominations).pack(pady=10)
result=tk.Text(window,height=12,width=30)
result.pack(pady=10)
window.mainloop()