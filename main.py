

import json
import os
from datetime import datetime

FILENAME= "expenses.json"

if os.path.exists(FILENAME):
        with open(FILENAME,"r") as file:
            expense= json.load(file)
else:
        expense=[]



def save_data():
    with open(FILENAME, "w") as f:
      json.dump(expense, f, indent=4)

#  ...........add the expense ............

def add_expense():
    global expense

    #.............. format the date........

    now = datetime.now()
    formatted_date = now.strftime("%d-%b-%Y | %H:%M")
     
    
    name= input ("or bro aj kya kharida? : ")
    price= input("kitne ka kharida?  :")

    # .............category feature.............

    print("\n SELECT THE CATEGORY ......")
    print("1. Food | 2. Clothes | 3. Travel | 4. Bills | 5. Other  ")
    cat_map = {
        "1": "Food",
        "2": "Clothes",
        "3": "Travel",
        "4": "Bills",
        "5": "Other"
    }
    cat_choice=input("your expense category (1-5) :")
    category= cat_map.get(cat_choice, "other" )



    # dictionary
    item={"item_name":name , "item_cost" : price, "date": formatted_date ,"category" : category}
    expense.append(item)

    save_data()
    print (f"{name} added to expense list with cost {price} at {formatted_date} in {category} category!")

    print("expense added successfully !")

    # --- BUDGET REMINDER FEATURE ---
    total = 0
    for i in expense:
        try:
            total += int(i['item_cost'])
        except:
            continue 

    if total > 5000:
        print("\n" + "!"*40)
        print(f"🚨 ALERT: ur total expense is Rs {total}!")
        print("Bhai thoda hath rok ke kharch kar! 5000 cross ho gaya.")
        print("!"*40)

 
#  shows the expense

def show_expenses():
    global expense 
    print(" your all expenses ........")
    if not expense:
        print ("no expenses found !")

    else:
        total= 0

        for i, item in enumerate ( expense ,1):
           try:

                cost = int (item["item_cost"])
                print (f"{i}.{item['date']} --{item['item_name']} --{item['category']} --> {cost} rs ")
                total += cost
            
           except :
                print(f"{i}. {item.get('date', 'N/A')} -- {item['item_name']} --{item['category']} --> (Price error!)")
                
        print("-"* 30)
        print(f"  .......... Total expenses: {total}")
        print("-"* 30)

# delete the expense 
def delete_expense():
    global expense

    show_expenses()   # shows the previous expense 

    if not expense:
        return
    
    try:
        index= int (input("which item you want to delete : "))

        remove_item= expense.pop(index - 1)
        save_data()
        print(f"{remove_item['item_name']} removed successfully")

    except (ValueError,IndexError):
        print ("invalid choice ....try again")

# edit /update the expense 
def edit_expense():
    global expense
    show_expenses()
    if not expense:
        return
    
    try:
        index= int (input("which item  or cost you want to update : "))-1

        if 0<=index < len(expense):
            print(f"old data : {expense[index] ['item_name'] } - Rs{expense[index]['item_cost']}")

            new_item= input ("which new item you want to add or update :")
            new_cost= input ("which new cost you want to add or update :")

            if new_item:
                expense[index]['item_name'] = new_item
            
            if new_cost:
                expense[index]['item_cost'] = new_cost

            save_data()

            u_name= expense[index]['item_name']
            u_cost= expense[index]['item_cost']


       

            print(f"'{u_name}' with cost '{u_cost}' updated successfully")


        else :
            print("number is not in the expense list .....")


    except (ValueError,IndexError):
        print ("invalid choice ....try again")




while True:
    print( "." * 30)
    print("EXPENSE TRACKER MENU")
    print( "." * 30)

   
    print("1. Add expense ")
    print("2. Show expenses")
    print("3. Edit_expense")
    print("4. Delete expense ")
    print("5. Exit ")

    print("." * 30)

    choice= input ("enter your choice (1/2/3/4/5) : ")


    if choice=="1":
        add_expense()

    elif choice == "2" :
        show_expenses()


    elif choice == "3" :
        edit_expense()


    elif choice == "4":
        delete_expense()


    elif choice == "5":
        print ("bye bye ......\nsave your money (0 0)")
        break

    else:
        print(" invalid choice , please try again ...")



