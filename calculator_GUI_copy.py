import tkinter as tk 

class Calculator:
    def __init__(self,root):
        self.root=root # these are global variables for all class functions
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        self.expression=""  #A plain Python string that remembers what the user has typed so far "7 + 8".
        self.display_text = tk.StringVar() # A special Tkinter variable linked to the screen. Whenever you update display_text, the screen updates automatically.
        display = tk.Entry(
            root,
            textvariable=self.display_text,
            font=("Arial", 22),
            bd=10,
            relief="ridge",
            justify="right",
            state="readonly"
        )
        display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)
        # Button layout
        buttons = [
                    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
                    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
                    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
                    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
                ]
        
        button_frame = tk.Frame(root)
        button_frame.pack(expand=True, fill="both", padx=10, pady=10)
        
        for (text, row, col) in buttons:
                    btn = tk.Button(
                        button_frame,
                        text=text,
                        font=("Arial", 16, "bold"),
                        command=lambda t=text: self.on_button_click(t)
                    )
                    btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        
                # Make grid cells expand evenly
        for i in range(1, 5):
                    button_frame.rowconfigure(i, weight=1)
        for j in range(4):
                    button_frame.columnconfigure(j, weight=1)
        
    def on_button_click(self, char):
                if char == "C":
                    self.expression = ""
                    self.display_text.set("")
                elif char == "=":
                    try:
                        result = str(eval(self.expression))
                        self.display_text.set(result)
                        self.expression = result
                    except ZeroDivisionError:
                        self.display_text.set("Cannot divide by 0")
                        self.expression = ""
                    except Exception:
                        self.display_text.set("Error")
                        self.expression = ""
                else:
                    self.expression += str(char)
                    self.display_text.set(self.expression)
        
 
if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()       