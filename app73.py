import tkinter as tk
import random
import string

def generation():
    try:
        
        length = int(entry.get())
        if length <= 0:
            label.config(text="Enter a number")
            return
        
        letters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(letters) for _ in range(length))
        label.config(text=password)
    except ValueError:
        label.config(text="Enter a number please")

window = tk.Tk()
window.geometry('500x500')
window.title("password generator")


tk.Label(window, text="enter the amount of characters you want in your password:").pack(pady=5)
entry = tk.Entry(window)
entry.pack(pady=5)


button = tk.Button(window, text="generate a password", command=generation)
button.pack(pady=20)
label = tk.Label(window, text="", font=("Impact", 20))
label.pack(pady=20)

window.mainloop()
