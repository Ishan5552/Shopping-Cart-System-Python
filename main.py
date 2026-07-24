import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime

import json
import os

cart = []
products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 800,
    "Headphone": 1500,
    "Mobile": 18000,
    "Smart Watch": 3500,
    "Pendrive": 700,
    "Speaker": 2500,
    "Charger": 250,
    "Handfree": 150
}

def update_price(event):
    product = product_combo.get()

    if product in products:
        entry_price.delete(0, tk.END)
        entry_price.insert(0, str(products[product]))

# Add Product
def add_product():
    name = product_combo.get()
    price = entry_price.get()
    qty = entry_qty.get()

    if name == "" or price == "" or qty == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    total = float(price) * int(qty)

    cart.append({
        "name": name,
        "price": float(price),
        "qty": int(qty),
        "total": total
    })

    update_cart()

    product_combo.set("")
    entry_price.delete(0, tk.END)
    entry_qty.delete(0, tk.END)

# Update List
def update_cart():
    listbox.delete(0, tk.END)

    grand_total = 0

    for item in cart:
        listbox.insert(
            tk.END,
            f"{item['name']} | ₹{item['price']} x {item['qty']} = ₹{item['total']}"
        )
        grand_total += item["total"]

    total_label.config(text=f"Grand Total = ₹{grand_total}")

# Remove Product
def remove_product():
    selected = listbox.curselection()

    if selected:
        cart.pop(selected[0])
        update_cart()
    else:
        messagebox.showwarning("Warning", "Select a product first")

# Save Cart
def save_cart():
    with open("cart_data.json", "w") as file:
        json.dump(cart, file)

    messagebox.showinfo("Success", "Cart Saved Successfully")


# Load Cart
def load_cart():
    global cart

    if os.path.exists("cart_data.json"):
        with open("cart_data.json", "r") as file:
            cart = json.load(file)

        update_cart()

# Clear Cart
def clear_cart():
    global cart

    cart.clear()
    update_cart()

#Auto Save On Exit
def exit_program():
    save_cart()
    root.destroy()

#Search Product
def search_product():
    name = product_combo.get().lower()

    listbox.delete(0, tk.END)

    found = False

    for item in cart:
        if name in item["name"].lower():
            listbox.insert(
                tk.END,
                f"{item['name']} | ₹{item['price']} x {item['qty']} = ₹{item['total']}"
            )
            found = True

    if not found:
        messagebox.showinfo("Search", "Product Not Found")

#Update Quantity
def update_quantity():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a Product")
        return

    try:
        new_qty = int(entry_qty.get())

        cart[selected[0]]["qty"] = new_qty
        cart[selected[0]]["total"] = cart[selected[0]]["price"] * new_qty

        update_cart()

        messagebox.showinfo("Success", "Quantity Updated")

    except:
        messagebox.showerror("Error", "Enter Valid Quantity")

# Generate Bill
def generate_bill():

    if len(cart) == 0:
        messagebox.showwarning("Warning", "Cart is Empty")
        return

    bill = tk.Toplevel(root)
    customer = entry_customer.get()
    mobile = entry_mobile.get()
    bill.title("Shopping Bill")
    bill.geometry("500x650")

    text = tk.Text(bill, font=("Courier New", 12))
    text.pack(fill="both", expand=True)

    text.insert(tk.END, "====================================\n")
    text.insert(tk.END, "      SHOPPING CART BILL\n")
    text.insert(tk.END, "====================================\n\n")
    text.insert(tk.END, f"Customer : {customer}\n")
    text.insert(tk.END, f"Mobile   : {mobile}\n\n")
    now = datetime.now()
    text.insert(tk.END, f"Date : {now.strftime('%d-%m-%Y')}\n")
    text.insert(tk.END, f"Time : {now.strftime('%I:%M:%S %p')}\n\n")

    grand_total = 0

    for item in cart:
        text.insert(
            tk.END,
            f"{item['name']}\n"
            f"₹{item['price']} x {item['qty']} = ₹{item['total']}\n\n"
        )

        grand_total += item["total"]
    # GST & Discount

    gst = grand_total * 0.18

    discount = 0
    if grand_total >= 50000:
        discount = grand_total * 0.05

    final_total = grand_total + gst - discount

    text.insert(tk.END, "------------------------------------\n")
    text.insert(tk.END, f"Subtotal      : ₹{grand_total:.2f}\n")
    text.insert(tk.END, f"GST (18%)     : ₹{gst:.2f}\n")
    text.insert(tk.END, f"Discount (5%) : ₹{discount:.2f}\n")
    text.insert(tk.END, "------------------------------------\n")
    text.insert(tk.END, f"Final Total   : ₹{final_total:.2f}\n")
    text.insert(tk.END, "------------------------------------\n\n")
    text.insert(tk.END, "Thank You For Shopping ❤️")




# Window
root = tk.Tk()
root.configure(bg="#E8F6F3")
root.title("Shopping Cart System")
root.geometry("700x720")

tk.Label(root,
         text="🛒 Shopping Cart System",
         font=("Arial",22,"bold"),
         bg="#E8F6F3",
         fg="darkblue").pack(pady=15)

#Develop By Ishan Rathore
tk.Label(root,
         text="Developed By : Ishan Rathore",
         font=("Arial",10,"italic"),
         bg="#E8F6F3",
         fg="gray").pack()

# Customer Name
tk.Label(root,
         text="Customer Name",
         bg="#E8F6F3",
         font=("Arial",11,"bold")).pack()

entry_customer = tk.Entry(root,
                          width=35,
                          font=("Arial",11))
entry_customer.pack(pady=2)

# Mobile Number
tk.Label(root,
         text="Mobile Number",
         bg="#E8F6F3",
         font=("Arial",11,"bold")).pack()

entry_mobile = tk.Entry(root,
                        width=35,
                        font=("Arial",11))
entry_mobile.pack(pady=5)

#ComboBox
tk.Label(root,
         text="Select Product",
         bg="#E8F6F3",
         font=("Arial",11,"bold")).pack()

product_combo = ttk.Combobox(
    root,
    values=list(products.keys()),
    width=32,
    font=("Arial",11),
    state="readonly"
)

product_combo.pack()

product_combo.bind("<<ComboboxSelected>>", update_price)

# Price
tk.Label(root,
         text="Price",
         bg="#E8F6F3",
         font=("Arial",11,"bold")).pack()
entry_price = tk.Entry(root,
                       width=35,
                       font=("Arial",11))
entry_price.pack()

# Quantity
tk.Label(root,
         text="Quantity",
         bg="#E8F6F3",
         font=("Arial",11,"bold")).pack()
entry_qty = tk.Entry(root,
                     width=35,
                     font=("Arial",11))
entry_qty.pack()

# Buttons
tk.Button(root, text="Add Product",
          command=add_product,
          bg="green",
          fg="white",width=20).pack(pady=5)

tk.Button(root,
          text="Search Product",
          command=search_product,
          bg="brown",
          fg="white",width=20).pack(pady=5)

tk.Button(root,
          text="Update Quantity",
          command=update_quantity,
          bg="darkgreen",
          fg="white",width=20).pack(pady=5)

tk.Button(root, text="Remove Product",
          command=remove_product,
          bg="red",
          fg="white",width=20).pack()

# Listbox
listbox = tk.Listbox(root,
                     width=75,
                     height=10,
                     font=("Consolas",11))
listbox.pack(pady=10)

# Total
total_label = tk.Label(root,
                       text="Grand Total = ₹0",
                       font=("Arial",16,"bold"),
                       fg="green",
                       bg="#E8F6F3")
total_label.pack()

tk.Button(root,
          text="Save Cart",
          command=save_cart,
          bg="blue",
          fg="white",width=20).pack(pady=5)

tk.Button(root,
          text="Load Cart",
          command=load_cart,
          bg="orange",
          fg="white",width=20).pack()

tk.Button(root,
          text="Clear Cart",
          command=clear_cart,
          bg="purple",
          fg="white",width=20).pack(pady=5)

tk.Button(root,
          text="Generate Bill",
          command=generate_bill,
          bg="darkblue",
          fg="white",
          width=20).pack(pady=5)

tk.Button(root,
          text="Exit",
          command=exit_program,
          bg="black",
          fg="white",
          width=20).pack(pady=5)

#Auto Load on Startup
load_cart()

root.mainloop()