import tkinter as tk
from tkinter import messagebox
import math


WINDOW_COLOR = "#EAF4F6"
DISPLAY_COLOR = "#F8FCFC"
BUTTON_COLOR = "#DCEEF2"
OPERATOR_COLOR = "#A7CFC4"
CLEAR_COLOR = "#B9D8D0"
EQUAL_COLOR = "#5B9E91"
TEXT_COLOR = "#274C4B"
BORDER_COLOR = "#82B3A8"
EQUAL_TEXT_COLOR = "#FFFFFF"

DISPLAY_FONT = ("Times New Roman", 26)
BUTTON_FONT = ("Times New Roman", 19)
ROOT_FONT = ("DejaVu Sans", 24)

WINDOW_WIDTH = 380
WINDOW_HEIGHT = 580


class Calculator:

    def __init__(self, root):

        self.root = root

        self.root.title("Калькулятор")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        self.root.configure(bg=WINDOW_COLOR)

        self.display_text = tk.StringVar()
        self.just_calculated = False

        self.create_display()
        self.create_buttons()

        self.root.bind_all("<Key>", self.keyboard_input)

        self.display.focus_set()


    def create_display(self):

        self.display = tk.Entry(
            self.root,
            textvariable=self.display_text,
            font=DISPLAY_FONT,
            justify="right",
            bg=DISPLAY_COLOR,
            fg=TEXT_COLOR,
            bd=0,
            relief="flat",
            state="readonly",
            readonlybackground=DISPLAY_COLOR,
            highlightthickness=2,
            highlightbackground=BORDER_COLOR,
            highlightcolor=BORDER_COLOR
        )

        self.display.grid(
            row=0,
            column=0,
            columnspan=4,
            padx=14,
            pady=(20, 12),
            ipady=15,
            sticky="nsew"
        )


    def create_button(
        self,
        text,
        row,
        column,
        command,
        color=BUTTON_COLOR,
        columnspan=1,
        font=BUTTON_FONT,
        text_color=TEXT_COLOR
    ):

        button = tk.Button(
            self.root,
            text=text,
            command=command,
            font=font,
            bg=color,
            fg=text_color,
            activebackground=color,
            activeforeground=text_color,
            bd=1,
            relief="solid",
            highlightthickness=1,
            highlightbackground=BORDER_COLOR,
            highlightcolor=BORDER_COLOR
        )

        button.grid(
            row=row,
            column=column,
            columnspan=columnspan,
            padx=2,
            pady=2,
            ipady=8,
            sticky="nsew"
        )


    def create_buttons(self):

        self.create_button(
            "C", 1, 0,
            self.clear_display,
            CLEAR_COLOR
        )

        self.create_button(
            "√", 1, 1,
            self.square_root,
            OPERATOR_COLOR,
            font=ROOT_FONT
        )

        self.create_button(
            "DEL", 1, 2,
            self.delete_last,
            CLEAR_COLOR
        )

        self.create_button(
            "÷", 1, 3,
            lambda: self.add_to_expression("/"),
            OPERATOR_COLOR
        )

        self.create_button("7", 2, 0,
                           lambda: self.add_to_expression("7"))

        self.create_button("8", 2, 1,
                           lambda: self.add_to_expression("8"))

        self.create_button("9", 2, 2,
                           lambda: self.add_to_expression("9"))

        self.create_button(
            "×", 2, 3,
            lambda: self.add_to_expression("*"),
            OPERATOR_COLOR
        )

        self.create_button("4", 3, 0,
                           lambda: self.add_to_expression("4"))

        self.create_button("5", 3, 1,
                           lambda: self.add_to_expression("5"))

        self.create_button("6", 3, 2,
                           lambda: self.add_to_expression("6"))

        self.create_button(
            "-", 3, 3,
            lambda: self.add_to_expression("-"),
            OPERATOR_COLOR
        )

        self.create_button("1", 4, 0,
                           lambda: self.add_to_expression("1"))

        self.create_button("2", 4, 1,
                           lambda: self.add_to_expression("2"))

        self.create_button("3", 4, 2,
                           lambda: self.add_to_expression("3"))

        self.create_button(
            "+", 4, 3,
            lambda: self.add_to_expression("+"),
            OPERATOR_COLOR
        )

        self.create_button(
            "0", 5, 0,
            lambda: self.add_to_expression("0"),
            columnspan=2
        )

        self.create_button(
            ".", 5, 2,
            lambda: self.add_to_expression(".")
        )

        self.create_button(
            "=", 5, 3,
            self.calculate,
            EQUAL_COLOR,
            text_color=EQUAL_TEXT_COLOR
        )

        for column in range(4):
            self.root.grid_columnconfigure(column, weight=1)

        for row in range(1, 6):
            self.root.grid_rowconfigure(row, weight=1)


    def add_to_expression(self, symbol):

        if symbol == ",":
            symbol = "."

        current_text = self.display_text.get()

        if self.just_calculated:

            if symbol in "0123456789.(":
                current_text = ""

            self.just_calculated = False

        if symbol == ".":

            current_number = ""

            for character in reversed(current_text):

                if character in "+-*/()":
                    break

                current_number = character + current_number

            if "." in current_number:
                return

            if current_text == "" or current_text[-1] in "+-*/(":
                current_text += "0"

        elif symbol in "+*/":

            if current_text == "":
                return

            if current_text[-1] in "+-*/(":
                return

        elif symbol == "-":

            if current_text != "":

                if current_text[-1] == "-":
                    return

        elif symbol == "(":

            if current_text:

                if current_text[-1].isdigit() or current_text[-1] in ".)":
                    return

        elif symbol == ")":

            if current_text == "" or current_text[-1] in "+-*/.(":
                return

            if current_text.count("(") <= current_text.count(")"):
                return

        self.display_text.set(current_text + symbol)


    def clear_display(self):

        self.display_text.set("")
        self.just_calculated = False


    def delete_last(self):

        current_text = self.display_text.get()

        self.display_text.set(current_text[:-1])

        self.just_calculated = False


    def evaluate_expression(self, expression):

        allowed_symbols = "0123456789.+-*/() "

        for symbol in expression:

            if symbol not in allowed_symbols:
                raise ValueError

        if "**" in expression or "//" in expression:
            raise ValueError

        result = eval(expression, {"__builtins__": {}}, {})

        return result


    def calculate(self):

        expression = self.display_text.get()

        if expression == "":
            return

        try:

            result = self.evaluate_expression(expression)

            if not math.isfinite(result):
                raise ValueError

            if isinstance(result, float):

                result = round(result, 10)

                if result.is_integer():
                    result = int(result)

            self.display_text.set(str(result))

            self.just_calculated = True

        except ZeroDivisionError:

            messagebox.showerror(
                "Ошибка",
                "На ноль делить нельзя!!!!!!!!!!",
                parent=self.root
            )

        except (SyntaxError, ValueError, TypeError, OverflowError):

            messagebox.showerror(
                "Ошибка",
                "Некорректное математическое выражение!",
                parent=self.root
            )


    def square_root(self):

        expression = self.display_text.get()

        if expression == "":
            return

        try:

            number = self.evaluate_expression(expression)

            if not math.isfinite(number):
                raise ValueError

            if number < 0:

                messagebox.showerror(
                    "Ошибка",
                    "Нельзя извлечь корень из отрицательного числа!!!!!!!!!!!!!!!",
                    parent=self.root
                )

                return

            result = math.sqrt(number)

            result = round(result, 10)

            if result.is_integer():
                result = int(result)

            self.display_text.set(str(result))

            self.just_calculated = True

        except ZeroDivisionError:

            messagebox.showerror(
                "Ошибка",
                "На ноль делить нельзя!!!!!!",
                parent=self.root
            )

        except (SyntaxError, ValueError, TypeError, OverflowError):

            messagebox.showerror(
                "Ошибка",
                "Некорректное выражение!!!!",
                parent=self.root
            )


    def keyboard_input(self, event):

        symbol = event.char
        key = event.keysym

        if symbol and symbol in "0123456789.,+-*/()":

            self.add_to_expression(symbol)

            return "break"

        elif key == "Return" or key == "KP_Enter" or symbol == "=":

            self.calculate()

            return "break"

        elif key == "BackSpace":

            self.delete_last()

            return "break"

        elif key == "Escape" or symbol.lower() == "c":

            self.clear_display()

            return "break"

        elif symbol.lower() == "r":

            self.square_root()

            return "break"


if __name__ == "__main__":

    root = tk.Tk()

    calculator = Calculator(root)

    root.mainloop()