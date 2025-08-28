import tkinter as tk
from tkinter import messagebox
import csv

# Function to save data into CSV
def save_data():
    name = entry_name.get().strip()
    email = entry_email.get().strip()
    phone = entry_phone.get().strip()
    message = entry_message.get("1.0", tk.END).strip()

    if not name or not email or not phone or not message:
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        # Always open CSV in append mode
        with open("contacts.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            
            # If file is empty, write headers
            if file.tell() == 0:
                writer.writerow(["Name", "Email", "Phone", "Message"])
            
            # Write user data
            writer.writerow([name, email, phone, message])

        messagebox.showinfo("Success", "Contact saved successfully!")

        # Clear form after save
        entry_name.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_phone.delete(0, tk.END)
        entry_message.delete("1.0", tk.END)

    except Exception as e:
        messagebox.showerror("Error", f"Failed to save contact!\n{e}")

# Tkinter Window
root = tk.Tk()
root.title("Contact Form")
root.geometry("400x400")

# Labels and Inputs
tk.Label(root, text="Name:").pack(anchor="w", padx=10, pady=5)
entry_name = tk.Entry(root, width=40)
entry_name.pack(padx=10)

tk.Label(root, text="Email:").pack(anchor="w", padx=10, pady=5)
entry_email = tk.Entry(root, width=40)
entry_email.pack(padx=10)

tk.Label(root, text="Phone:").pack(anchor="w", padx=10, pady=5)
entry_phone = tk.Entry(root, width=40)
entry_phone.pack(padx=10)

tk.Label(root, text="Message:").pack(anchor="w", padx=10, pady=5)
entry_message = tk.Text(root, width=40, height=5)
entry_message.pack(padx=10)

# Submit Button
tk.Button(root, text="Save Contact", command=save_data, bg="blue", fg="white").pack(pady=20)

root.mainloop()