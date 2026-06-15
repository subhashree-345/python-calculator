import tkinter as tk

# Function to update the display
def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

# Function to clear the display
def clear():
    entry.delete(0, tk.END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Main window
window = tk.Tk()
window.title("Calculator")
window.geometry("320x400")

# Display
entry = tk.Entry(window, font=("Arial", 20), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 1
col = 0

for button in buttons:
    if button == "=":
        tk.Button(window, text=button, width=5, height=2,
                  font=("Arial", 18),
                  command=calculate).grid(row=row, column=col)
    else:
        tk.Button(window, text=button, width=5, height=2,
                  font=("Arial", 18),
                  command=lambda b=button: click(b)).grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
tk.Button(window, text="C", width=22, height=2,
          font=("Arial", 18),
          command=clear).grid(row=row, column=0, columnspan=4)

window.mainloop()