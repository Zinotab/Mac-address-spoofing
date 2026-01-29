import uuid
import tkinter as tk

# Hard-coded allowed MAC address (example)
ALLOWED_MAC = "12:12:12:12:12:12"

def get_mac_address():
    mac_int = uuid.getnode()
    mac = ':'.join(f'{(mac_int >> i) & 0xff:02x}' for i in range(40, -1, -8))
    return mac.lower()

def check_auth():
    current_mac = get_mac_address()
    mac_label.config(text=f"Detected MAC: {current_mac}")

    if current_mac == ALLOWED_MAC:
        result_label.config(
            text="You are authenticated",
            fg="green"
        )
    else:
        result_label.config(
            text="You are not allowed",
            fg="red"
        )

root = tk.Tk()
root.title("MAC Authentication Demo")
root.geometry("360x200")
root.resizable(False, False)

title = tk.Label(root, text="MAC Authentication Demo", font=("Arial", 14, "bold"))
title.pack(pady=10)

mac_label = tk.Label(root, text=f"Detected MAC: {get_mac_address()}", font=("Arial", 10))
mac_label.pack(pady=5)

check_button = tk.Button(root, text="Authenticate", command=check_auth)
check_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
