import hashlib
import tkinter as tk
from tkinter import messagebox
# https://docs.python.org/3/library/tkinter.html

# Tkinter limit - only one main root window per process
# hashwindow - custom variable, parent window
# tk - module
# Tk() - constructor
# .title - classic app title
# .geometry - resolution
hashwindow = tk.Tk()
hashwindow.title("gui-hash in Python")
hashwindow.geometry("500x300")

# Function for hashing
def hash_message(type_hash):
    message_input = entry.get()
    if not message_input:  # No input?
        messagebox.showwarning("Input Error", "No message inputted.")
        return

    if type_hash == "sha256":
        message_hash = hashlib.sha256(message_input.encode()).hexdigest()
    elif type_hash == "md5":
        message_hash = hashlib.md5(message_input.encode()).hexdigest()
    else:
        message_hash = "Unknown algorithm"

    result_label.config(text=message_hash)

# Labels and Buttons
tk.Label(hashwindow, bg="gray", text="Enter your message and then choose the hash type:").pack(pady=5)
entry = tk.Entry(hashwindow, width=50)
entry.pack(pady=5) # 5 pixels padding between stuff
tk.Button(hashwindow, text="Hash Message (SHA-256)", command=lambda: hash_message("sha256")).pack(pady=5)
tk.Button(hashwindow, text="Hash Message (MD5)", command=lambda: hash_message("md5")).pack(pady=5)
hashwindow.configure(bg="gray")

# Result
tk.Label(hashwindow, bg="gray", text="Hashed output:").pack(pady=5)
result_label = tk.Label(hashwindow, text="", wraplength=380)
result_label.pack(pady=5)

# Function to copy result to clipboard
def copy_to_clipboard():
    text = result_label.cget("text")  # Get
    if text: # Without if, clicking the copy button will copy nothing.
        hashwindow.clipboard_clear()  # Clear
        hashwindow.clipboard_append(text)  # Add
        hashwindow.update()  # If program closes then the copy will be lost without this

# Copy button
tk.Button(hashwindow, text="Copy", command=copy_to_clipboard).pack(pady=5)

# Maintain window being open in the first place
hashwindow.mainloop()