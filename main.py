from tkinter import *
from tkinter import ttk
from time import strftime

root = Tk()
root.title("Smiley")
root.geometry("1920x1080")

# Smiley
label1 = ttk.Label(anchor="ne", text="🙂", font=("Segoe UI Emoji", 100))
label1.pack()

# smiley area touches cursor
def entered(event):
    label1["text"] = "😊"
# smiley area doesn't touches cursor
def leaving(event):
    label1["text"] = "🙂"

# digital clock script variable
def update_time():
    # Format the time as a string (HH:MM:SS AM/PM)
    current_time = strftime('%H:%M:%S %p') 
    # Update the label configuration with the new time string
    clock_label.config(text=current_time)
    # Schedule the function to run again after 1000 milliseconds (1 second)
    clock_label.after(1000, update_time)


# 2. Configure a label to display the time
clock_label = Label(root, font=("calibri", 50, "bold"), background="purple", foreground="white")
# Place the label in the center of the window
clock_label.pack(anchor='center', padx=20, pady=20)

# 3. Start the time updating function
update_time()


label1.bind("<Enter>", entered)
label1.bind("<Leave>", leaving)

root.mainloop()