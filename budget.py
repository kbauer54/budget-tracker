# ================== IMPORTS ==================


import customtkinter as ctk
import json     # built into python, handles reading and writing JSON files
import os       # lets us check if a file exists


# ================== APP SETUP ==================


# build the window object, sort of like a blank canvas
app = ctk.CTk()
app.title("Budget Tracker") # sets the title bar text
app.geometry("800x600") # sets the window size
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1) # tells both columns to share the space evenly, centers content
app.grid_columnconfigure(2, weight=1)


# ================== FUNCTIONS ==================


# function for saving expenses
def save_expenses():
    # opens a file for writing, creates it if it doesn't exist
    with open("expenses.json", "w") as outfile: # clean way to open files that auto closes them when done
        json.dump(expenses, outfile) # converts the list to JSON and writes it to the file

# function for loading expenses
def load_expenses():
    # check if the file exists before reading it
    if os.path.exists("expenses.json"):
        with open("expenses.json", "r") as outfile:
            # read the file and convert it back to a Python list
            return json.load(outfile)
    return []

# load expenses with our load expenses function
expenses = load_expenses()

# define a function for updating our total
def update_total():
    total = sum(expense["amount"] for expense in expenses)
    total_label.configure(text=f"Total: ${total:.2f}")

# define a function that fetches text from the amount input
# prints it to the console
def add_expense():
    amount = amount_entry.get()
    if amount == "":
        return
    try: # try the following, and if it goes wrong, don't crash, jump to ValueError
        amount = float(amount)
    except ValueError:
        error_label.configure(text="Please enter a valid number")
        app.after(3000, lambda: error_label.configure(text=""))
        return
    amount = float(amount)
    category = category_var.get()

    # save expense as category and amount
    # use a dictionary with two keys: category and amount
    expense = {"category": category, "amount": amount}
    expenses.append(expense)

    # refresh our expenses
    refresh_expenses()

    amount_entry.delete(0, "end") # clears the field when the button is pressed

    # update the total
    update_total()

    # save expenses on every added expense
    save_expenses()

# for deleting an expense we need to do the following
# 1. remove the expense from the expenses list
# 2. remove the row from the screen
# 3. update the total
# 4. save the updated list to the file
# cleanest way is to clear and re-render the list rather than trying to remove one specific row widget

# define a delete expenses function
def delete_expense(index):
    expenses.pop(index) # removes an item from the list at a specific position
    save_expenses()
    refresh_expenses()

# function for refreshing our expenses
def refresh_expenses():
    for widget in scroll_frame.winfo_children(): # returns all widgets inside the scroll frame so we can destroy them before re-rendering
        widget.destroy()
    render_expenses()
    update_total()

# render expenses when we reload the app
def render_expenses():
    for index, expense in enumerate(expenses): # enumerate gives both the index and the value as we loop
        row_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent", corner_radius=0)
        row_frame.pack(fill="x", padx=5, pady=2)

        cat_label = ctk.CTkLabel(row_frame, text=expense["category"], width=150, anchor="w")
        cat_label.pack(side="left")

        amt_label = ctk.CTkLabel(row_frame, text=f"${expense['amount']:.2f}", width=100, anchor="w")
        amt_label.pack(side="left")

        # add a delete button for each expense
        # hover is for color change on hover
        # command=lambda is the new thing:
            # we don't just do "command=delete_expense(index)" because that would delete the expense immediately when the row is created
            # instead we want it to happen when we click the x button
            # "lambda index=index: delete_expense(index)" creates a small throwaway function that waits to be called
            # the "index=index" part captures the current value of index at the row, that way when the x is pressed, it deletes the row that you click on
        del_button = ctk.CTkButton(row_frame, text="X", width=30, fg_color="transparent", hover_color="red", command=lambda index=index: delete_expense(index))
        del_button.pack(side="right")

# function for clearing all expenses
# we are making our own message box popup
def clear_expenses():
    # create a new window on top of the main one
    dialog = ctk.CTkToplevel(app)
    dialog.title("Clear Expenses")
    dialog.geometry("300x150")
    dialog.grab_set() # locks focus to the dialog

    msg = ctk.CTkLabel(dialog, text="Are you sure you want to\nclear all expenses?", font=("Arial", 14))
    msg.pack(pady=20)

    button_frame = ctk.CTkFrame(dialog, fg_color="transparent")
    button_frame.pack()

    def confirm():
        expenses.clear()
        save_expenses()
        refresh_expenses()
        dialog.destroy() # closes the popup

    # make buttons for yes and no
    yes_btn = ctk.CTkButton(button_frame, text="Yes", width=100, fg_color="red", hover_color="darkred", command=confirm)
    yes_btn.pack(side="left", padx=10)

    no_btn = ctk.CTkButton(button_frame, text="Cancel", width=100, command=dialog.destroy)
    no_btn.pack(side="left", padx=10)


# ================== WIDGETS ==================


# create a frame
# widgets can sit inside this frame, rather than just the app window
# allows to better manage lining up widgets
input_frame = ctk.CTkFrame(app, fg_color="transparent")
input_frame.grid(row=2, column=0, columnspan=3, pady=(10,2))

# creates a label widget, and app tells it which window to live inside
# text is the text content, font is the styling
label = ctk.CTkLabel(app, text="Budget Tracker", font=("Arial", 24, "bold"), pady=2)
# places 20 pixels of padding on bottom and top (y-axis) so it's not crammed in
label.grid(row=0, column=0, columnspan=3, pady=20)

# entry place for an expense amount
amount_entry = ctk.CTkEntry(input_frame, placeholder_text="Enter amount", width=140) # entry is an input field
amount_entry.pack(side="left", padx=5)

# category dropdown menu for each expense
# StringVar is a special variable type that tkinter uses to track the current value of a widget like a dropdown
# CTkOptionMenu is the dropdown widget, variable links it to the StringVar so you can read what's selected
category_var = ctk.StringVar(value="Category")
category_menu = ctk.CTkOptionMenu(input_frame, values=["Food", "Gas", "Entertainment", "Bills", "Other"], variable=category_var, width=140)
category_menu.pack(side="left", padx=5)
# side="left" lines up widgets horizontally inside the frame, and padx=5 gives a small gap between each one

# connect the button to our add_expense function we defined above
# when the button is clicked it calls the "command" function
add_button = ctk.CTkButton(input_frame, text="Add Expense", command=add_expense, width=140)
add_button.pack(side="left", padx=5)

# add a label for error messages
error_label = ctk.CTkLabel(app, text="", text_color="red", font=("Arial", 12), width=200)
error_label.grid(row=3, column=0, columnspan=3, pady=2)

# frame for the expenses list
header_frame = ctk.CTkFrame(app, fg_color="transparent")
header_frame.grid(row=4, column=0, columnspan=3, padx=20, sticky="ew") # ew stretches the frame to sill the full width of its columns

# create labels for category and amount
category_header = ctk.CTkLabel(header_frame, text="Category", font=("Arial", 13, "bold"), width=150, anchor="w") # anchor w aligns the label text left inside its fixed width
category_header.pack(side="left", padx=5)

amount_header = ctk.CTkLabel(header_frame, text="Amount", font=("Arial", 13, "bold"), width=100, anchor="w")
amount_header.pack(side="left", padx=(0, 5))

# insert a scrolling frame where our expenses will be
# fg_color sets the frame's color, corner_radius changes it from the default rounded corners to a basic rectangle
scroll_frame = ctk.CTkScrollableFrame(app, width=400, height=200, fg_color=("gray90", "gray17"), corner_radius=0)
scroll_frame.grid(row=5, column=0, columnspan=3, padx=20, pady=(0, 10), sticky="ew")

# add a total amount for expenses
total_label = ctk.CTkLabel(app, text="Total: $0.00", font=("Arial", 16, "bold"))
total_label.grid(row=6, column=0, columnspan=3, pady=10)

# clear button for the clear expenses function
clear_button = ctk.CTkButton(app, text="Clear All", width=100, fg_color="red", hover_color="darkred", command=clear_expenses)
clear_button.grid(row=7, column=0, columnspan=3, pady=(0, 10))


# ================== INITIAL CALLS AND MAIN LOOP ==================


# call our function to refresh expenses
refresh_expenses()

# update total for app loading
update_total()

# start the app running, without this the window would flash open then
# close right away. mainloop keeps it open and listens for input
app.mainloop()