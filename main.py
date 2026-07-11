from tkinter import *
from tkinter import messagebox
import csv

root = Tk()
root.title("Expense Tracker")
root.geometry("400x350")

Label(root, text="Expense Tracker", font=("Arial", 18, "bold")).pack(pady=10)

Label(root, text="Date").pack()
date_entry = Entry(root)
date_entry.pack()

Label(root, text="Category").pack()
category_entry = Entry(root)
category_entry.pack()

Label(root, text="Amount").pack()
amount_entry = Entry(root)
amount_entry.pack()

def save_expense():
    date = date_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()

    if date == "" or category == "" or amount == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

    messagebox.showinfo("Success", "Expense Saved!")

    date_entry.delete(0, END)
    category_entry.delete(0, END)
    amount_entry.delete(0, END)

Button(root, text="Save Expense", command=save_expense).pack(pady=20)

root.mainloop()