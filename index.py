import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator")
        self.root.geometry("350x500")
        self.root.config(bg="#f8e1f4")

        self.expression = ""

        # شاشة العرض
        self.display = tk.Entry(root, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify="right")
        self.display.pack(fill="both", padx=10, pady=10)

        # تاريخ العمليات
        self.history = tk.Text(root, height=6, bg="#fff0fa", font=("Arial", 10))
        self.history.pack(fill="both", padx=10, pady=5)

        # إطار الأزرار
        btn_frame = tk.Frame(root, bg="#f8e1f4")
        btn_frame.pack()

        buttons = [
            '7','8','9','/',
            '4','5','6','*',
            '1','2','3','-',
            '0','.','=','+',
            'C'
        ]

        row = 0
        col = 0

        for button in buttons:
            tk.Button(
                btn_frame,
                text=button,
                width=6,
                height=2,
                font=("Arial",14),
                bg="#ffb6e6",
                command=lambda b=button: self.click(b)
            ).grid(row=row, column=col, padx=5, pady=5)

            col += 1
            if col > 3:
                col = 0
                row += 1

    def click(self, button):
        if button == "=":
            try:
                result = str(eval(self.expression))
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, result)

                self.history.insert(tk.END, self.expression + " = " + result + "\n")

                self.expression = result
            except:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
                self.expression = ""

        elif button == "C":
            self.expression = ""
            self.display.delete(0, tk.END)

        else:
            self.expression += button
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, self.expression)


root = tk.Tk()
app = Calculator(root)
root.mainloop()
