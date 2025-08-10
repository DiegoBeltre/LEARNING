import tkinter as tk
from tkinter import messagebox

def estimatesize():
    try:
        foot = float(entry_foot.get())
        finger = float(entry_finger.get())
        if finger == 0:
            raise ZeroDivisionError
        length = foot / finger
        result = f"{length:.2f} inches\n\n"

        if length <= 4:
            result += "Hella small homie"
        elif 5 <= length < 7:
            result += "Good lookin meat mane"
        elif length >= 7:
            result += "GIMME A TASTE"

        messagebox.showinfo("Estimate Result", result)
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
    except ZeroDivisionError:
        messagebox.showerror("Math Error", "Finger length cannot be zero.")

# --- GUI Setup ---
root = tk.Tk()
root.title("DICK SIZE ESTIMATOR (DSE)")
root.geometry("350x200")
root.resizable(False, False)

tk.Label(root, text="Shoe Size:").pack(pady=5)
entry_foot = tk.Entry(root)
entry_foot.pack()

tk.Label(root, text="Finger Length:").pack(pady=5)
entry_finger = tk.Entry(root)
entry_finger.pack()

tk.Button(root, text="Estimate", command=estimate_size).pack(pady=15)

tk.Label(root, text="ESTIMATE COMPLETE", fg="gray").pack(side="bottom", pady=5)

root.mainloop()
