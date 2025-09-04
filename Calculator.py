import tkinter as tk

# Themes
LIGHT_THEME = {
    "bg": "#F2F2F2",
    "btn_bg": "#FFFFFF",
    "op_btn_bg": "#FF9500",
    "text": "#000000",
    "display_bg": "#FFFFFF"
}

DARK_THEME = {
    "bg": "#1C1C1C",
    "btn_bg": "#333333",
    "op_btn_bg": "#FF9500",
    "text": "#FFFFFF",
    "display_bg": "#000000"
}

class CalebCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Caleb Calculator")
        self.geometry("400x600")
        self.minsize(300, 400)
        self.theme = DARK_THEME
        self.expression = ""

        self.create_widgets()
        self.apply_theme()

        # Bind resize event to adjust buttons
        self.bind("<Configure>", self.on_resize)

    def create_widgets(self):
        # Toggle theme button
        self.toggle_btn = tk.Button(self, text="Light Mode", command=self.toggle_theme, bd=0)
        self.toggle_btn.grid(row=0, column=3, sticky="e", padx=10, pady=10)

        # Display Entry (row 1, col 0-3)
        self.display = tk.Entry(self, font=("Arial", 40, "bold"), bd=0,
                                justify="right", insertbackground=self.theme["text"])
        self.display.grid(row=1, column=0, columnspan=4, sticky="we", padx=10)
        self.display.insert(0, "0")

        # Buttons layout starting from row 2
        self.buttons = [
            ["AC", "+/-", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="]
        ]

        self.btn_widgets = {}

        for r, row in enumerate(self.buttons, start=2):
            c_offset = 0  # To handle 0 button spanning two columns
            for c, btn_text in enumerate(row):
                btn_color = self.theme["op_btn_bg"] if btn_text in ["÷", "×", "-", "+", "="] else self.theme["btn_bg"]
                fg_color = self.theme["text"]

                btn = tk.Button(
                    self,
                    text=btn_text,
                    font=("Arial", 24),
                    fg=fg_color,
                    bg=btn_color,
                    bd=0,
                    anchor="w",    # Left align text inside button
                    padx=15,       # Padding from left edge
                    command=lambda x=btn_text: self.press(x)
                )

                if btn_text == "0":
                    # Span 2 columns
                    btn.grid(row=r, column=c + c_offset, columnspan=2, sticky="nsew", padx=5, pady=5)
                    c_offset += 1  # Skip next column because of colspan
                else:
                    btn.grid(row=r, column=c + c_offset, sticky="nsew", padx=5, pady=5)

                self.btn_widgets[btn_text] = btn

        # Configure grid weights for resizing
        for i in range(4):
            self.columnconfigure(i, weight=1, uniform="col")
        for i in range(2, 7):
            self.rowconfigure(i, weight=1, uniform="row")

    def apply_theme(self):
        self.configure(bg=self.theme["bg"])
        self.display.configure(bg=self.theme["display_bg"], fg=self.theme["text"], insertbackground=self.theme["text"])
        self.toggle_btn.configure(bg=self.theme["btn_bg"], fg=self.theme["text"], activebackground=self.theme["btn_bg"])

        for btn_text, btn in self.btn_widgets.items():
            if btn_text in ["÷", "×", "-", "+", "="]:
                btn.configure(bg=self.theme["op_btn_bg"], fg=self.theme["text"], activebackground=self.theme["op_btn_bg"])
            else:
                btn.configure(bg=self.theme["btn_bg"], fg=self.theme["text"], activebackground=self.theme["btn_bg"])

    def toggle_theme(self):
        if self.theme == DARK_THEME:
            self.theme = LIGHT_THEME
            self.toggle_btn.configure(text="Dark Mode")
        else:
            self.theme = DARK_THEME
            self.toggle_btn.configure(text="Light Mode")
        self.apply_theme()

    def on_resize(self, event):
        # Make buttons square by setting height based on width
        for btn_text, btn in self.btn_widgets.items():
            w = btn.winfo_width()
            if w > 0:
                height_units = max(1, int(w / 15))
                btn.config(height=height_units)

        zero_btn = self.btn_widgets.get("0")
        if zero_btn:
            zero_btn.config(height=btn.cget("height"))

    def press(self, key):
        if key == "AC":
            self.expression = ""
            self.update_display("0")
        elif key == "+/-":
            self.toggle_sign()
        elif key == "=":
            self.calculate()
        elif key == "%":
            self.percent()
        else:
            if self.expression == "0":
                self.expression = ""
            self.expression += self.convert_operator(key)
            self.update_display(self.expression)

    def convert_operator(self, key):
        return {
            "÷": "/",
            "×": "*"
        }.get(key, key)

    def update_display(self, text):
        self.display.delete(0, tk.END)
        self.display.insert(0, text)

    def calculate(self):
        try:
            result = eval(self.expression)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.expression = str(result)
            self.update_display(self.expression)
        except:
            self.expression = ""
            self.update_display("Error")

    def toggle_sign(self):
        try:
            if self.expression:
                val = eval(self.expression)
                val = -val
                self.expression = str(val)
                self.update_display(self.expression)
        except:
            self.expression = ""
            self.update_display("Error")

    def percent(self):
        try:
            if self.expression:
                val = eval(self.expression)
                val = val / 100
                self.expression = str(val)
                self.update_display(self.expression)
        except:
            self.expression = ""
            self.update_display("Error")


if __name__ == "__main__":
    app = CalebCalculator()
    app.mainloop()