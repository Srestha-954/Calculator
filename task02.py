import tkinter as tk


def press(key):
    global expression
    expression += str(key)
    equation.set(expression)


def equal_press():
    try:
        global expression
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except ZeroDivisionError:
        equation.set("Error! /0")
        expression = ""
    except:
        equation.set("Error")
        expression = ""


def clear():
    global expression
    expression = ""
    equation.set("")


def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)

root = tk.Tk()
root.title("Professional Calculator")
root.geometry("350x500")
root.resizable(False, False)
root.configure(bg="#2C3E50")  

expression = ""
equation = tk.StringVar()

entry = tk.Entry(
    root, textvariable=equation,
    font=('Arial', 24), bd=10,
    insertwidth=2, width=14,
    borderwidth=8, relief="ridge",
    bg="#ECF0F1", fg="#2C3E50", justify="right"
)
entry.grid(row=0, column=0, columnspan=4, ipady=10, pady=10)


def create_button(text, row, col, bg, fg, command, colspan=1):
    btn = tk.Button(
        root, text=text, font=('Arial', 16, 'bold'),
        bg=bg, fg=fg, activebackground="#16A085", activeforeground="white",
        relief="raised", bd=3, padx=20, pady=20,
        command=command
    )
    btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")
    return btn


buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

for (text, row, col) in buttons:
    if text == "=":
        create_button(text, row, col, "#27AE60", "white", equal_press)
    elif text in ['+', '-', '*', '/']:
        create_button(text, row, col, "#E67E22", "white", lambda t=text: press(t))
    else:
        create_button(text, row, col, "#34495E", "white", lambda t=text: press(t))


create_button("C", 5, 0, "#C0392B", "white", clear, colspan=2)
create_button("⌫", 5, 2, "#8E44AD", "white", backspace, colspan=2)


for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()
