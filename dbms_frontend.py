#!/usr/bin/env python
# coding: utf-8

# In[1]:


import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

root = tk.Tk()
root.title("XYZ Clothing Management System")
root.state("zoomed")
root.configure(bg="#FFF0F5")


# Header,Footer
def create_header_footer(frame):
    header = tk.Label(frame, text="👔 Welcome to XYZ Clothing Management System", 
                      font=("Helvetica", 22, "bold"), bg="#1565c0", fg="white", pady=12)
    header.pack(fill="x", side="top")

    footer = tk.Label(frame, text="Made by team", 
                      font=("Helvetica", 10, "italic"), bg="#1565c0", fg="white", pady=5)
    footer.pack(fill="x", side="bottom")

def create_frame(color="#f0f4f8"):
    frame = tk.Frame(root, bg=color)
    frame.place(relwidth=1, relheight=1)
    return frame


def show_frame(frame):
    frame.tkraise()

#buttons
class AnimatedButton(tk.Button):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.default_bg = "#1565c0"
        self.default_fg = "white"
        self.hover_bg = "#0d47a1"
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.configure(bg=self.default_bg, fg=self.default_fg,
                       font=("Helvetica", 12, "bold"), relief="flat", padx=10, pady=6, bd=0)

    def on_enter(self, event):
        self.config(bg=self.hover_bg)

    def on_leave(self, event):
        self.config(bg=self.default_bg)

#frames
login_frame = create_frame("#f9f9f9")
dashboard_frame = create_frame("#f2f7fc")
orders_frame = create_frame("#fefefe")
employees_frame = create_frame("#fefefe")

for f in (login_frame, dashboard_frame, orders_frame, employees_frame):
    create_header_footer(f)

# login_page
login_box = tk.Frame(login_frame, bg="#ffffff", padx=30, pady=30, bd=2, relief="solid")
login_box.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(login_box, text="🔐 Manager Login", font=("Helvetica", 20, "bold"), bg="white", fg="#0d47a1").pack(pady=10)
tk.Label(login_box, text="Username", bg="white", fg="#333", font=("Helvetica", 12)).pack(anchor="w")
username_entry = tk.Entry(login_box, font=("Helvetica", 12), bd=1, relief="solid")
username_entry.pack(fill="x", pady=5)

tk.Label(login_box, text="Password", bg="white", fg="#333", font=("Helvetica", 12)).pack(anchor="w")
password_entry = tk.Entry(login_box, show="*", font=("Helvetica", 12), bd=1, relief="solid")
password_entry.pack(fill="x", pady=5)

AnimatedButton(login_box, text="Login", command=lambda: show_frame(dashboard_frame)).pack(pady=20)

#dashboard
dash_center = tk.Frame(dashboard_frame, bg=dashboard_frame["bg"])
dash_center.place(relx=0.5, rely=0.45, anchor="center")

AnimatedButton(dash_center, text="📦 View Orders", width=20, command=lambda: show_frame(orders_frame)).pack(pady=10)
AnimatedButton(dash_center, text="🧑 Employees", width=20, command=lambda: show_frame(employees_frame)).pack(pady=10)
AnimatedButton(dash_center, text="⬅ Logout", width=20, command=lambda: show_frame(login_frame)).pack(pady=20)

#orders_page
tk.Label(orders_frame, text="📦 Orders", font=("Helvetica", 22, "bold"), bg=orders_frame["bg"], fg="#0d47a1").pack(pady=20)
orders_table = ttk.Treeview(orders_frame, columns=("Order ID", "Customer", "Amount"), show="headings")
for col in orders_table["columns"]:
    orders_table.heading(col, text=col)
    orders_table.column(col, width=200, anchor="center")
orders_table.pack(pady=10)
orders_data = [
    (1001, "Alice", "Rs.120"),
    (1002, "Bob", "Rs.80"),
    (1003, "Charlie", "Rs.150"),
]
for row in orders_data:
    orders_table.insert("", "end", values=row)

AnimatedButton(orders_frame, text="⬅ Back", command=lambda: show_frame(dashboard_frame)).pack(pady=20)

#Employees_page
tk.Label(employees_frame, text="👔 Employees", font=("Helvetica", 22, "bold"), bg=employees_frame["bg"], fg="#0d47a1").pack(pady=20)
emp_table = ttk.Treeview(employees_frame, columns=("Emp ID", "Name", "Role", "Salary"), show="headings")
for col in emp_table["columns"]:
    emp_table.heading(col, text=col)
    emp_table.column(col, width=180, anchor="center")
emp_table.pack(pady=10)
emp_data = [
    ("E101", "John Doe", "Manager", "Rs.5000"),
    ("E102", "Jane Smith", "Cashier", "Rs.3000"),
    ("E103", "Sam Lee", "Stock", "Rs.2500"),
]
for row in emp_data:
    emp_table.insert("", "end", values=row)

AnimatedButton(employees_frame, text="⬅ Back", command=lambda: show_frame(dashboard_frame)).pack(pady=20)


show_frame(login_frame)
root.mainloop()


# In[ ]:




