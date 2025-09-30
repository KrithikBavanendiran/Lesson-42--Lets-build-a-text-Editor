import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        principal = float(entry_principal.get())
        time = float(entry_time.get())
        rate = float(entry_rate.get())

        interest = (principal * rate * time) / 100
        total_amount = principal + interest

        result_label.config(
            text=f"Interest: ${interest:.2f}\nTotal Amount Payable: ${total_amount:.2f}"
        )
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values.")

root = tk.Tk()
root.title("Interest Calculator")

tk.Label(root, text="Principal Amount ($):").pack(pady=5)
entry_principal = tk.Entry(root)
entry_principal.pack()

tk.Label(root, text="Time Period (years):").pack(pady=5)
entry_time = tk.Entry(root)
entry_time.pack()

tk.Label(root, text="Interest Rate (% per year):").pack(pady=5)
entry_rate = tk.Entry(root)
entry_rate.pack()

tk.Button(root, text="Calculate", command=calculate_interest).pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
