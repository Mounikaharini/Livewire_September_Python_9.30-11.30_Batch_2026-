
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("LIVEWIRE - Student Registration")
root.geometry("750x850")
root.configure(bg="#EAF0F6")

# ---------------- FUNCTIONS ----------------

def submit_form():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    password = password_entry.get()
    gender_value = gender.get()
    course_value = course_combo.get()
    city_value = city_combo.get()
    address_value = address_text.get("1.0", "end-1c")

    hobbies = []

    if python_var.get():
        hobbies.append("Python")
    if java_var.get():
        hobbies.append("Java")
    if web_var.get():
        hobbies.append("Web Development")

    if not name or not email or not phone or not password:
        messagebox.showwarning(
            "Missing Details",
            "Please fill all required fields!"
        )
        return

    if not gender_value:
        messagebox.showwarning("Selection", "Please select gender!")
        return

    if not course_value:
        messagebox.showwarning("Selection", "Please select a course!")
        return

    if not terms_var.get():
        messagebox.showerror(
            "Terms",
            "Please accept the terms and conditions!"
        )
        return

    result = f"""
STUDENT REGISTRATION DETAILS

Name       : {name}
Email      : {email}
Phone      : {phone}
Password   : ********
Gender     : {gender_value}
Course     : {course_value}
City       : {city_value}
Hobbies    : {', '.join(hobbies) if hobbies else 'None'}
Address    : {address_value}
"""

    messagebox.showinfo("Registration Successful", result)


def clear_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

    gender.set("")
    course_combo.set("")
    city_combo.set("")

    python_var.set(0)
    java_var.set(0)
    web_var.set(0)
    terms_var.set(0)

    address_text.delete("1.0", tk.END)

    result_label.config(text="Form cleared!")

    messagebox.showinfo("Clear", "All fields have been cleared!")


def show_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        password_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        password_button.config(text="Show")


def about_app():
    messagebox.showinfo(
        "About",
        "LIVEWIRE Student Registration Application\n"
        "Developed using Python Tkinter"
    )


def exit_app():
    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    )

    if answer:
        root.destroy()


def key_event(event):
    result_label.config(
        text=f"Keyboard key pressed: {event.keysym}"
    )


def mouse_event(event):
    result_label.config(text="Mouse clicked on the form!")


# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="STUDENT REGISTRATION FORM",
    font=("Arial", 20, "bold"),
    bg="#17365D",
    fg="white",
    pady=15
)
title.pack(fill="x")

# ---------------- MAIN FRAME ----------------

main_frame = tk.Frame(root, bg="white", padx=25, pady=20)
main_frame.pack(padx=25, pady=20, fill="both", expand=True)

# ---------------- ENTRY WIDGETS ----------------

tk.Label(
    main_frame,
    text="Student Name:",
    bg="white",
    font=("Arial", 11)
).grid(row=0, column=0, sticky="w", pady=8)

name_entry = tk.Entry(main_frame, width=30, font=("Arial", 11))
name_entry.grid(row=0, column=1, pady=8)

tk.Label(
    main_frame,
    text="Email:",
    bg="white",
    font=("Arial", 11)
).grid(row=1, column=0, sticky="w", pady=8)

email_entry = tk.Entry(main_frame, width=30, font=("Arial", 11))
email_entry.grid(row=1, column=1, pady=8)

tk.Label(
    main_frame,
    text="Phone Number:",
    bg="white",
    font=("Arial", 11)
).grid(row=2, column=0, sticky="w", pady=8)

phone_entry = tk.Entry(main_frame, width=30, font=("Arial", 11))
phone_entry.grid(row=2, column=1, pady=8)

tk.Label(
    main_frame,
    text="Password:",
    bg="white",
    font=("Arial", 11)
).grid(row=3, column=0, sticky="w", pady=8)

password_entry = tk.Entry(
    main_frame,
    width=22,
    show="*",
    font=("Arial", 11)
)
password_entry.grid(row=3, column=1, sticky="w", pady=8)

password_button = tk.Button(
    main_frame,
    text="Show",
    command=show_password
)
password_button.grid(row=3, column=1, sticky="e", padx=5)

# ---------------- RADIO BUTTON ----------------

tk.Label(
    main_frame,
    text="Gender:",
    bg="white",
    font=("Arial", 11)
).grid(row=4, column=0, sticky="w", pady=8)

gender = tk.StringVar(value="")

radio_frame = tk.Frame(main_frame, bg="white")
radio_frame.grid(row=4, column=1, sticky="w")

tk.Radiobutton(
    radio_frame,
    text="Male",
    variable=gender,
    value="Male",
    bg="white"
).pack(side="left")

tk.Radiobutton(
    radio_frame,
    text="Female",
    variable=gender,
    value="Female",
    bg="white"
).pack(side="left")

tk.Radiobutton(
    radio_frame,
    text="Other",
    variable=gender,
    value="Other",
    bg="white"
).pack(side="left")

# ---------------- CHECK BUTTON ----------------

tk.Label(
    main_frame,
    text="Hobbies:",
    bg="white",
    font=("Arial", 11)
).grid(row=5, column=0, sticky="w", pady=8)

python_var = tk.IntVar()
java_var = tk.IntVar()
web_var = tk.IntVar()

check_frame = tk.Frame(main_frame, bg="white")
check_frame.grid(row=5, column=1, sticky="w")

tk.Checkbutton(
    check_frame,
    text="Python",
    variable=python_var,
    bg="white"
).pack(side="left")

tk.Checkbutton(
    check_frame,
    text="Java",
    variable=java_var,
    bg="white"
).pack(side="left")

tk.Checkbutton(
    check_frame,
    text="Web",
    variable=web_var,
    bg="white"
).pack(side="left")

# ---------------- COMBOBOX ----------------

tk.Label(
    main_frame,
    text="Select Course:",
    bg="white",
    font=("Arial", 11)
).grid(row=6, column=0, sticky="w", pady=8)

course_combo = ttk.Combobox(
    main_frame,
    values=[
        "Python Programming",
        "Java Programming",
        "Full Stack Development",
        "Data Science",
        "AI and Machine Learning"
    ],
    width=27,
    state="readonly"
)
course_combo.grid(row=6, column=1, sticky="w", pady=8)

# ---------------- SECOND COMBOBOX ----------------

tk.Label(
    main_frame,
    text="Select City:",
    bg="white",
    font=("Arial", 11)
).grid(row=7, column=0, sticky="w", pady=8)

city_combo = ttk.Combobox(
    main_frame,
    values=["Salem", "Chennai", "Coimbatore", "Erode", "Madurai"],
    width=27,
    state="readonly"
)
city_combo.grid(row=7, column=1, sticky="w", pady=8)

# ---------------- TEXT WIDGET ----------------

tk.Label(
    main_frame,
    text="Address:",
    bg="white",
    font=("Arial", 11)
).grid(row=8, column=0, sticky="nw", pady=8)

address_text = tk.Text(
    main_frame,
    width=30,
    height=4,
    font=("Arial", 10)
)
address_text.grid(row=8, column=1, pady=8)

# ---------------- TERMS CHECKBUTTON ----------------

terms_var = tk.IntVar()

tk.Checkbutton(
    main_frame,
    text="I accept the Terms and Conditions",
    variable=terms_var,
    bg="white"
).grid(row=9, column=1, sticky="w", pady=10)

# ---------------- BUTTONS ----------------

button_frame = tk.Frame(main_frame, bg="white")
button_frame.grid(row=10, column=0, columnspan=2, pady=20)

tk.Button(
    button_frame,
    text="SUBMIT",
    bg="#198754",
    fg="white",
    width=12,
    command=submit_form
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="CLEAR",
    bg="#F0AD4E",
    fg="black",
    width=12,
    command=clear_form
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="ABOUT",
    bg="#2874A6",
    fg="white",
    width=12,
    command=about_app
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="EXIT",
    bg="#DC3545",
    fg="white",
    width=12,
    command=exit_app
).pack(side="left", padx=5)

# ---------------- LABEL ----------------

result_label = tk.Label(
    main_frame,
    text="Fill the registration form",
    bg="white",
    fg="#17365D",
    font=("Arial", 11, "bold")
)
result_label.grid(row=11, column=0, columnspan=2, pady=10)

# ---------------- MENU BAR ----------------

menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Clear", command=clear_form)
file_menu.add_command(label="Exit", command=exit_app)

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=about_app)

menu_bar.add_cascade(label="File", menu=file_menu)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# ---------------- EVENT BINDING ----------------

root.bind("<Key>", key_event)
root.bind("<Button-1>", mouse_event)

# ---------------- MAIN LOOP ----------------

root.mainloop()
