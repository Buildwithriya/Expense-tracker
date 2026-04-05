import tkinter as tk
import json
import os
from datetime import datetime
from tkinter import messagebox
from PIL import Image,ImageTk

root= tk.Tk()
#  Image Load 
bg_image = Image.open("expense.jpg") 
bg_image = bg_image.resize((500, 600), Image.Resampling.LANCZOS) 
bg_photo = ImageTk.PhotoImage(bg_image)

# set as backgroung img
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1) 
bg_label.image = bg_photo


root.title (" EXPENSE TRACKER ")
root.geometry("500x500")

root.config( bg="#000000")
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

def save_budget(amount):
    with open("settings.json", "w") as f:
        json.dump({"current_savings": amount}, f)

def load_budget():
    if os.path.exists("settings.json"):
        try:
            with open("settings.json", "r") as f:
                data = json.load(f)
                return data.get("current_savings", 0)
        except:
            return 0
    return 0
current_savings= load_budget()


FILENAME= "expenses.json"

if os.path.exists(FILENAME):
        with open(FILENAME,"r") as file:
            expense= json.load(file)
else:
        expense=[]






def save_data(expense_item):
    try:

        with open("expenses.json", "r") as file:
            expense = json.load(file)
    except FileNotFoundError:
        
       expense = []
 
    #new  data added
    expense.append(expense_item)

    # save back in file
    with open("expenses.json", "w") as file:
        json.dump(expense, file, indent=4)


def update_savings():
    global current_savings 
    new_savings= update_entry.get()
    if new_savings.isdigit():
        current_savings= int(new_savings)
        save_budget(current_savings)
        savings_display.config(text=f"TOTAL SAVINGS 💰 : {current_savings}₹")
        update_entry.delete(0,tk.END)
        messagebox.showinfo("Updated", f"New Budget set: ₹{current_savings}")
    else:
        messagebox.showerror("Error", "Please enter a valid number!")


savings_display = tk.Label(root, text = f" TOTAL SAVINGS 💰 :{current_savings} ", fg= "#000000", bg= "#FD08A3", font= ("arial",18, "bold"))
savings_display.grid(row=0, column=0, columnspan=2, pady=20)

update_entry = tk.Entry(root, width=15)
update_entry.grid(row=1, column=0, padx=10, pady=10, sticky="e") 

update_btn = tk.Button(root, text="Set Monthly Budget", command=update_savings, bg="#18BC9C", fg="white")
update_btn.grid(row=1, column=1, padx=10, pady=10, sticky="w") 


#  ...........add the expense ............

def add_expense():
    global current_savings
    
    Amount = Amount_entry.get()
    Item = Item_entry.get()
    Category = selected_categories.get()

    if Amount.isdigit() and Item :
        current_savings -= int(Amount)
        save_budget(current_savings)
        savings_display.config(text=f"Current Savings 💰 : {current_savings}₹")
        expense_item={
                "date":datetime.now().strftime("%d-%b-%Y | %H:%M"),
                "Item":Item,
                "Amount":Amount,
                "Category": Category
                            
            
                }

        messagebox.showinfo("✅ saved! ", f" spent ₹ {Amount} on {Item}")
        # print(f"saving : {Item}--{Amount} in {Category }")
        messagebox.showinfo("✅ success! ", "expense added succesfully!")
        expense.append(expense_item)
        save_data(expense_item) 
        messagebox.showinfo("Saved", "Data saved !") 
            
        Item_entry.delete(0,tk.END)
        Amount_entry.delete(0,tk.END)
        
    else:
        
        messagebox.showwarning(" ⚠️ Input Error !" ," Opps!  please fill all fields!")
    

    # --- BUDGET REMINDER FEATURE ---
    total_budget= current_savings
    warning_limit=total_budget*0.10
    if current_savings <= 0:
        messagebox.showwarning("budger alert!",f"🤖alert: your savings are dead ☠️")
    elif current_savings <= warning_limit:
        messagebox.showwarning("bugdet alert!",f"🤖Alert: 🤑💹please spent slowly! 10% of your saving left")
       

# categories for dropdown menu
categories=["Food","clothes","bills","travel","work","fun","other"]
selected_categories=tk.StringVar(root)
selected_categories.set(categories[0])  #default value

category_menu=tk.OptionMenu(root,selected_categories, *categories)
category_menu.grid(row=4,column=1,pady=5, padx=10,sticky="w")
category_menu.config(bg="#000000",fg="white",font=("arial",12,"bold"))




# ----for widget -----
tk.Label(root, text="--------------------------------------------", bg="#0C0C0C", fg="grey").grid(row=2, columnspan=2)


tk.Label(root, text= "CATEGORY :" ,bg="#FD08A3").grid (row=4,column=0,sticky="e")



tk.Label (root,text= "ITEM:" , bg="#FD08A3").grid (row=5,column=0,sticky="e")
Item_entry= tk.Entry(root)
Item_entry.grid(row=5,column=1, pady=5,padx=10,sticky="w")

tk.Label (root,text= "AMOUNT:" , bg="#FD08A3").grid (row=6,column=0,sticky="e")
Amount_entry= tk.Entry(root)
Amount_entry.grid(row=6,column=1,pady=5,padx=10,sticky="w")

add_btn=tk.Button(root, text ="Add Expense", bg= "#F88AE0",command= add_expense)
add_btn.grid(row=7,column=1,columnspan=2,pady=20,sticky="w")

# history button----------
def show_history_window():
    history_win= tk.Toplevel(root)
    history_win.title("expense history")
    history_win.geometry("400x400")
    history_win.config(bg="#000000")
    tk.Label(history_win, text="📊 SPENDING LOG", font=("Arial", 14, "bold"), 
             bg="#1A1A1A", fg="#FD08A3").pack(pady=10)
    frame = tk.Frame(history_win)
    frame.pack(padx=10, pady=10, fill="both", expand=True)

    scrollbar = tk.Scrollbar(frame)
    scrollbar.pack(side="right", fill="y")

    # List's Text widget
    text_display = tk.Text(frame, wrap="none", yscrollcommand=scrollbar.set, 
                           font=("Courier", 10), bg="#2D2D2D", fg="white")
    text_display.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=text_display.yview)
    stats={}
    def delete_item(idx):
       
        global current_savings
        ans = messagebox.askyesno("Confirm", "do you want to delete ?")
        if not ans: return

        try:

            with open("expenses.json", "r") as f:
                 data = json.load(f)
        
        #  Refund the money
            refund_amt = int(data[idx].get('Amount', 0))
            current_savings += refund_amt
            save_budget(current_savings) # Save settings
            savings_display.config(text=f"TOTAL SAVINGS 💰 : {current_savings}₹")

            #  Remove from list
            data.pop(idx)
            
            #  Save back to file
            with open("expenses.json", "w") as f:
                json.dump(data, f, indent=4)
            
            messagebox.showinfo("Deleted", "deleted amount refunded!")
            history_win.destroy() # Window close
            show_history_window()
        except Exception as e:
            messagebox.showerror("Error", f"some error: {e}")
    # 4. FETCH DATA FROM JSON 
    if os.path.exists("expenses.json"):
        with open("expenses.json", "r", encoding="utf-8") as file:
            try:
                data = json.load(file)
                # Header row
                text_display.insert("end", f"{'ACTION':<8} | {'DATE':<18} | {'CATEGORY':<15}|{'ITEM':<12}  | {'AMT'}\n")
                text_display.insert("end", "-"*45 + "\n")
                
                # Reverse loop for latest first
                for i, ex in enumerate(data):
                   btn = tk.Button(text_display, text="❌", bg="#F06CCD", fg="white", 
                                font=("Arial", 7, "bold"), command=lambda i= i: delete_item(i))
                   text_display.window_create("end", window=btn)

                   
                   item_name = ex.get('Item', 'N/A')
                   amt = int(ex.get('Amount', 0))
                   cat = ex.get('Category', 'Other') 
                    
                    # History line insert
                   text_display.insert("end", f"{ex.get('date', 'N/A'):<18} | {cat:<15}| {item_name:<12} | ₹{amt}\n")
                    
                    #  total calculate category wise
                   if cat in stats:
                       stats [cat] += amt
                   else:
                       stats[cat] = amt

                #  Category-wise Summary 
                text_display.insert("end", "\n\n" + "="*15 + "categories total 🪙" + "="*15 + "\n")
                if not stats:
                    text_display.insert("end", "No categories found!")
                else:
                    for Category, total in stats.items():
                         text_display.insert("end", f"📂 {Category:<15}: ₹{total}\n")
                grand_total = sum(stats.values())
                text_display.insert("end", "-"*45 + "\n")
                text_display.insert("end", f"💰 TOTAL SPENT: ₹{grand_total}\n")
            except:
                text_display.insert("end", "JSON file is empty or corrupted!")
   

   
    text_display.config(state="disabled")

history_btn = tk.Button(root, text="View History 📜", bg="#3498DB", fg="white", 
                        font=("arial", 12, "bold"), command=show_history_window)
history_btn.grid(row=8, column=0, columnspan=2, pady=10)





if __name__=="__main__":
   root.mainloop()