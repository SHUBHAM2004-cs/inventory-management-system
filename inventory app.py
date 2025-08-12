import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List

# -----------------------------
# Data Models
# -----------------------------
inventory: Dict[str, Dict] = {}
sales_data: List[Dict] = []

# -----------------------------
# Core Functions
# -----------------------------

def add_product():
    pid = entry_pid.get().strip()
    name = entry_name.get().strip()
    price = entry_price.get().strip()
    qty = entry_qty.get().strip()

    if pid in inventory:
        messagebox.showerror("Error", "Product ID already exists.")
        return
    try:
        price_val = float(price)
        qty_val = int(qty)
    except ValueError:
        messagebox.showerror("Error", "Invalid price or quantity.")
        return

    inventory[pid] = {"name": name, "price": price_val, "quantity": qty_val}
    messagebox.showinfo("Success", f"Product '{name}' added.")
    update_inventory_view()

def update_inventory_view():
    for row in tree.get_children():
        tree.delete(row)
    for pid, info in inventory.items():
        tree.insert("", "end", values=(pid, info['name'], f"₹{info['price']:.2f}", info['quantity']))

def sell_product():
    pid = entry_pid2.get().strip()
    qty = entry_qty2.get().strip()
    if pid not in inventory:
        messagebox.showerror("Error", "Product not found.")
        return
    try:
        qty_val = int(qty)
    except ValueError:
        messagebox.showerror("Error", "Invalid quantity.")
        return

    if qty_val > inventory[pid]['quantity']:
        messagebox.showerror("Error", f"Not enough stock. Available: {inventory[pid]['quantity']}")
        return

    inventory[pid]['quantity'] -= qty_val
    revenue = qty_val * inventory[pid]['price']
    sales_data.append({"product_id": pid, "quantity": qty_val, "revenue": revenue})
    messagebox.showinfo("Success", f"Sold {qty_val} unit(s) of '{inventory[pid]['name']}'")
    update_inventory_view()

def restock_product():
    pid = entry_pid3.get().strip()
    qty = entry_qty3.get().strip()
    if pid not in inventory:
        messagebox.showerror("Error", "Product not found.")
        return
    try:
        qty_val = int(qty)
    except ValueError:
        messagebox.showerror("Error", "Invalid quantity.")
        return

    inventory[pid]['quantity'] += qty_val
    messagebox.showinfo("Success", f"Restocked {qty_val} unit(s) of '{inventory[pid]['name']}'")
    update_inventory_view()

def generate_sales_report():
    if not sales_data:
        messagebox.showinfo("Sales Report", "No sales recorded yet.")
        return
    total_items = sum(s['quantity'] for s in sales_data)
    total_revenue = sum(s['revenue'] for s in sales_data)
    messagebox.showinfo("Sales Report", f"Total Items Sold: {total_items}\nTotal Revenue: ₹{total_revenue:.2f}")

# -----------------------------
# Tkinter GUI
# -----------------------------

root = tk.Tk()
root.title("Inventory Management System")
root.geometry("750x600")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

# Tab 1: Add Product
tab_add = ttk.Frame(notebook)
notebook.add(tab_add, text="Add Product")

tk.Label(tab_add, text="Product ID:").grid(row=0, column=0, padx=5, pady=5)
entry_pid = tk.Entry(tab_add)
entry_pid.grid(row=0, column=1, padx=5, pady=5)

tk.Label(tab_add, text="Name:").grid(row=1, column=0, padx=5, pady=5)
entry_name = tk.Entry(tab_add)
entry_name.grid(row=1, column=1, padx=5, pady=5)

tk.Label(tab_add, text="Price:").grid(row=2, column=0, padx=5, pady=5)
entry_price = tk.Entry(tab_add)
entry_price.grid(row=2, column=1, padx=5, pady=5)

tk.Label(tab_add, text="Quantity:").grid(row=3, column=0, padx=5, pady=5)
entry_qty = tk.Entry(tab_add)
entry_qty.grid(row=3, column=1, padx=5, pady=5)

btn_add = tk.Button(tab_add, text="Add Product", command=add_product)
btn_add.grid(row=4, column=0, columnspan=2, pady=10)

# Tab 2: View Inventory
tab_view = ttk.Frame(notebook)
notebook.add(tab_view, text="View Inventory")

columns = ("ID", "Name", "Price", "Quantity")
tree = ttk.Treeview(tab_view, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)
tree.pack(fill="both", expand=True, padx=10, pady=10)

btn_refresh = tk.Button(tab_view, text="Refresh", command=update_inventory_view)
btn_refresh.pack(pady=5)

# Tab 3: Sell Product
tab_sell = ttk.Frame(notebook)
notebook.add(tab_sell, text="Sell Product")

tk.Label(tab_sell, text="Product ID:").grid(row=0, column=0, padx=5, pady=5)
entry_pid2 = tk.Entry(tab_sell)
entry_pid2.grid(row=0, column=1, padx=5, pady=5)

tk.Label(tab_sell, text="Quantity to Sell:").grid(row=1, column=0, padx=5, pady=5)
entry_qty2 = tk.Entry(tab_sell)
entry_qty2.grid(row=1, column=1, padx=5, pady=5)

btn_sell = tk.Button(tab_sell, text="Sell Product", command=sell_product)
btn_sell.grid(row=2, column=0, columnspan=2, pady=10)

# Tab 4: Restock
tab_restock = ttk.Frame(notebook)
notebook.add(tab_restock, text="Restock Product")

tk.Label(tab_restock, text="Product ID:").grid(row=0, column=0, padx=5, pady=5)
entry_pid3 = tk.Entry(tab_restock)
entry_pid3.grid(row=0, column=1, padx=5, pady=5)

tk.Label(tab_restock, text="Quantity to Add:").grid(row=1, column=0, padx=5, pady=5)
entry_qty3 = tk.Entry(tab_restock)
entry_qty3.grid(row=1, column=1, padx=5, pady=5)

btn_restock = tk.Button(tab_restock, text="Restock Product", command=restock_product)
btn_restock.grid(row=2, column=0, columnspan=2, pady=10)

# Tab 5: Sales Report
tab_report = ttk.Frame(notebook)
notebook.add(tab_report, text="Sales Report")

btn_report = tk.Button(tab_report, text="Generate Sales Report", command=generate_sales_report)
btn_report.pack(pady=20)

root.mainloop()
