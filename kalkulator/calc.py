import tkinter as tk
from tkinter import Button, messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Basic Calculator")

        # Variables for input and result
        self.input_var = tk.StringVar()
        self.result_var = tk.StringVar()
        # Entry for input
        self.entry = tk.Entry(self.root, textvariable=self.input_var, font=('Arial', 20), justify='right')
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipadx=10, ipady=10)
        self.result_entry = tk.Entry(self.root, textvariable=self.result_var, font=('Arial', 20), justify='right', state='readonly')
        self.result_entry.grid(row=1, column=0, columnspan=4, padx=10, pady=10, ipadx=10, ipady=10)

        buttons = [
            ('C', 2, 0), ('/', 2, 1), ('*', 2, 2), ('-', 2, 3),
            ('7', 3, 0), ('8', 3, 1), ('9', 3, 2), ('+', 3, 3),
            ('4', 4, 0), ('5', 4, 1), ('6', 4, 2), ('=', 4, 3),
            ('1', 5, 0), ('2', 5, 1), ('3', 5, 2), ('.', 5, 3)
        ]
        for text_row_col in buttons:
            text, row, col = text_row_col
            button = tk.Button(self.root, text=text, font=('Arial', 18), width=5, height=2, command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5)

    def on_button_click(self, char):
        if char == 'C':
            self.input_var.set("")
            self.result_var.set("")
            return
        elif char == '=':
            try:
                result = eval(self.input_var.get())
                self.result_var.set(str(result))
            except Exception:
                messagebox.showerror("Error", "Invalid input")
                self.result_var.set("")
        else:
            current = self.input_var.get()
            self.input_var.set(current + char)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()