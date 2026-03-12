import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import threading
import time

from whatsapp_service import start_driver, send_message

driver = None
selected_file = None


def upload_excel():
    global selected_file
    selected_file = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx")])
    if selected_file:
        messagebox.showinfo("Success", "Excel file loaded")


def send_bulk_messages():
    global driver

    if not selected_file:
        messagebox.showerror("Error", "Upload Excel file first")
        return

    message_template = message_text.get("1.0", tk.END).strip()
    if not message_template:
        messagebox.showerror("Error", "Enter a message")
        return

    try:
        delay_seconds = int(delay_entry.get())
        if delay_seconds < 5:
            messagebox.showerror("Error", "Delay should be at least 5 seconds")
            return
    except:
        messagebox.showerror("Error", "Enter valid delay time")
        return

    df = pd.read_excel(selected_file)

    required_columns = ["Name", "Phone", "Status"]
    for col in required_columns:
        if col not in df.columns:
            messagebox.showerror("Error", f"Missing column: {col}")
            return

    driver = start_driver()

    for index, row in df.iterrows():
        if str(row["Status"]).strip().lower() == "pending":
            name = str(row["Name"]).strip()
            phone = str(row["Phone"]).strip()

            personalized_message = message_template.replace("{name}", name)

            print(f"Sending to {name} ({phone})")

            success = send_message(driver, phone, personalized_message)

            if success:
                df.at[index, "Status"] = "Sent"
            else:
                df.at[index, "Status"] = "Failed"

            df.to_excel(selected_file, index=False)
            time.sleep(delay_seconds)

    messagebox.showinfo("Done", "All messages processed")


def start_thread():
    threading.Thread(target=send_bulk_messages).start()


# GUI
root = tk.Tk()
root.title("WhatsApp Bulk Sender")
root.geometry("500x500")

tk.Button(root, text="Upload Excel File", command=upload_excel).pack(pady=10)

tk.Label(root, text="Write Message (use {name} for personalization):").pack()

message_text = tk.Text(root, height=10, width=55)
message_text.pack(pady=10)

tk.Label(root, text="Delay between messages (seconds):").pack()

delay_entry = tk.Entry(root)
delay_entry.insert(0, "10")  # default delay
delay_entry.pack(pady=5)

tk.Button(root, text="Send Messages", command=start_thread, bg="green", fg="white").pack(pady=20)

root.mainloop()