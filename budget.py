import customtkinter as ctk

# build the window object, sort of like a blank canvas
app = ctk.CTk()
app.title("Budget Tracker") # sets the title bar text
app.geometry("800x600") # sets the window size
app.grid_columnconfigure(0, weight=1)
app.grid_columnconfigure(1, weight=1) # tells both columns to share the space evenly, centers content
app.grid_columnconfigure(2, weight=1)

# create an empty list for storing expenses input
expenses = []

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

    # insert expenses into the frame
    row_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
    row_frame.pack(fill="x", padx=5, pady=2) # fill=x makes the row stretch the whole width

    # now two labels side by side, one for cat, one for amount
    cat_label = ctk.CTkLabel(row_frame, text=expense["category"], width=150, anchor="w")
    cat_label.pack(side="left")

    amt_label = ctk.CTkLabel(row_frame, text=f"${expense['amount']:.2f}", width=100, anchor="w")
    amt_label.pack(side="left", padx=(2, 0))

    amount_entry.delete(0, "end") # clears the field when the button is pressed
    total = sum(expense["amount"] for expense in expenses)
    total_label.configure(text=f"Total: ${total:.2f}")  # f-string, a way to embed variables directly into text
                                                        # the :.2f part formats the number to always show 2 decimal places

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

# start the app running, without this the window would flash open then
# close right away. mainloop keeps it open and listens for input
app.mainloop()
