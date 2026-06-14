import tkinter as tk

root = tk.Tk()
root.title("Mark & Code Display")

# Heading
title = tk.Label(root, text="Student Details", font=("Arial", 18, "bold"))
title.pack()

# Mark
mark = tk.Label(root, text="Mark: 85", font=("Arial", 14))
mark.pack()

# Code (like subject code or student code)
code = tk.Label(root, text="Code: PY101", font=("Arial", 14))
code.pack()

root.mainloop()