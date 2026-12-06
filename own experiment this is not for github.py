import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("Registration Form")
root.geometry("1000x400")
root.configure(bg="lightcoral")

#heading label
heading=tk.Label(root,text="Resistration Form",font=("Cambria",20,"bold"),
                 bg="mediumpurple")
heading.grid(row=0,column=0,columnspan=2,pady=20)

#username. label
user_label=tk.Label(root,text="Name of the canditate:",font=("Arial",12),
                    bg="tan")
user_label.grid(row=1,column=0,padx=10,pady=10)

#username entry
user_entry=tk.Entry(root,font=("Cambria",12))
user_entry.grid(row=1,column=1,padx=10,pady=10)

#email label
email=tk.Label(root,text="Email Id:",font=("Arial",20,"bold"),
               bg="lightblue")
email.grid(row=2,column=0,padx=10,pady=10)

#email entry
email_entry=tk.Entry(root,font=("Cambria",12))
email_entry.grid(row=2,column=1,padx=10,pady=10)

#mobile label
mobile_label=tk.Label(root,text="Mobile Number:",font=("Arial",12),
                      bg="green")
mobile_label.grid(row=3,column=0,padx=10,pady=10)

#mobile entry
mobile_entry=tk.Entry(root,font=("Cambria",14))
mobile_entry.grid(row=3,column=1,padx=10,pady=10)

#submit button
submit_btn=tk.Button(root,text="submit",
                     font=("Arial",16),
                     bg="white")
submit_btn.grid(row=4,column=1,padx=20,pady=20)
root.mainloop()
