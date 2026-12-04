import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("Login Form")
root.geometry("400x300")
root.configure(bg="lightblue")

#Heading label
heading=tk.Label(root,text="Login Form",font=("Arial",20,"bold"),
                                              bg="mediumpurple")
heading.grid(row=0,column=0,columnspan=2,pady=20)

#username label
user_label=tk.Label(root,text="Username:",font=("Arial",12),
                    bg="tan")
user_label.grid(row=1,column=0,padx=10,pady=10)

#username entry
user_entry=tk.Entry(root,font=("Arial",12))
user_entry.grid(row=1,column=1,padx=10,pady=10)

#password label
pas_label=tk.Label(root,text="Password:",
                   font=("Arial",12),
                   bg="lightgreen")
pas_label.grid(row=2,column=0,padx=10,pady=10)

#password entry
pas_entry=tk.Entry(root,font=("Arial",12),show='*')
pas_entry.grid(row=2,column=1,padx=10,pady=10)

#submit function
def login():
    username=user_entry.get()
    password=pas_entry.get()

    if username=="Harish"and password=="56508":
        messagebox.showinfo("Login","Login Successful!")
    else:
        messagebox.showerror("Login","Invalid username or password")

#submit button
submit_btn=tk.Button(root,text="Submit",
                     font=("Arial",12),
                     command=login)
submit_btn.grid(row=3,column=0,columnspan=2,pady=20)
root.mainloop()









