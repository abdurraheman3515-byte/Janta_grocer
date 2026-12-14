from tkinter import *
def Display_customer_Entry():
    print("Button clicked")

    root = Tk()
    #root.geometry("500x300")
    #root.resizable(False, False)
    root.title("customer Entry")

    label = Label( root,text="Entry Customer Details",font=("Arial", 35, "bold"))
    label.grid(row=0, column=0,columnspan=2,padx=5, pady=5)

    label1 = Label( root,text="Customer Name",font=("Arial", 20, "bold"))
    label1.grid(row=1, column=0,padx=5, pady=5)

    s1 = Entry(root,font=("Arial", 20, "bold"))
    s1.grid(row=1, column=1,padx=5, pady=5)

    label2 = Label( root,text="Customer ID  :",font=("Arial", 20, "bold"))
    label2.grid(row=2, column=0,padx=5, pady=5)

    s2 = Entry(root,font=("Arial", 20, "bold"))
    s2.grid(row=2, column=1,padx=5, pady=5)

    label3 = Label( root,text="Mobile No :",font=("Arial", 20, "bold"))
    label3.grid(row=3, column=0,padx=5, pady=5)

    s3 = Entry(root,font=("Arial", 20, "bold"))
    s3.grid(row=3, column=1,padx=5, pady=5)


    button = Button(root,text="Submit",font=("Arial", 20, "bold"),command=Display_customer_Entry)
    button.grid(row=5, column=1,padx=5, pady=5)


