"""Tkinter-based graphical interface for the scientific calculator."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from scientific_calculator import Calculator


class CalculatorApp(ttk.Frame):
    """Tkinter frame that renders the graphical calculator UI."""

    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, padding=20)
        self.calculator = Calculator()
        self.pack(fill=tk.BOTH, expand=True)

        self.operation_var = tk.StringVar()
        self._label_to_key: dict[str, str] = {}
        self.entries: list[ttk.Entry] = []
        self.result_var = tk.StringVar(value="")

        self._build_widgets()
        self._update_input_fields()

    def _build_widgets(self) -> None:
        title = ttk.Label(self, text="Simple Scientific Calculator", font=("Segoe UI", 16, "bold"))
        title.pack(anchor=tk.CENTER, pady=(0, 10))

        description = ttk.Label(
            self,
            text=(
                "Select an operation, enter the required values, and press "
                "Calculate to see the result."
            ),
            wraplength=360,
            justify=tk.CENTER,
        )
        description.pack(anchor=tk.CENTER, pady=(0, 15))

        operations_frame = ttk.Frame(self)
        operations_frame.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(operations_frame, text="Operation:").pack(side=tk.LEFT)

        labels = []
        for key, operation in self.calculator.available_operations():
            label = f"{key}. {operation.name}"
            labels.append(label)
            self._label_to_key[label] = key

        self.operation_var.set(labels[0])

        operation_combo = ttk.Combobox(
            operations_frame,
            textvariable=self.operation_var,
            values=labels,
            state="readonly",
            width=30,
        )
        operation_combo.pack(side=tk.LEFT, padx=(10, 0))
        operation_combo.bind("<<ComboboxSelected>>", lambda _event: self._update_input_fields())

        self.input_frame = ttk.Frame(self)
        self.input_frame.pack(fill=tk.X, pady=(0, 15))

        button_frame = ttk.Frame(self)
        button_frame.pack(fill=tk.X)

        calculate_button = ttk.Button(button_frame, text="Calculate", command=self._calculate)
        calculate_button.pack(side=tk.LEFT)

        clear_button = ttk.Button(button_frame, text="Clear", command=self._clear)
        clear_button.pack(side=tk.LEFT, padx=(10, 0))

        result_frame = ttk.Frame(self)
        result_frame.pack(fill=tk.X, pady=(15, 0))

        ttk.Label(result_frame, text="Result:").pack(anchor=tk.W)
        result_label = ttk.Label(result_frame, textvariable=self.result_var, font=("Segoe UI", 12))
        result_label.pack(anchor=tk.W, pady=(5, 0))

    def _clear(self) -> None:
        for entry in self.entries:
            entry.delete(0, tk.END)
        self.result_var.set("")

    def _update_input_fields(self) -> None:
        for child in self.input_frame.winfo_children():
            child.destroy()
        self.entries.clear()

        key = self._selected_key()
        operation = self.calculator.operations.get(key)
        if operation is None:
            return

        for index in range(1, operation.arg_count + 1):
            row = ttk.Frame(self.input_frame)
            row.pack(fill=tk.X, pady=2)
            label = ttk.Label(row, text=f"Value #{index}:")
            label.pack(side=tk.LEFT)

            entry = ttk.Entry(row, width=20)
            entry.pack(side=tk.LEFT, padx=(10, 0))
            self.entries.append(entry)

    def _calculate(self) -> None:
        key = self._selected_key()
        operation = self.calculator.operations.get(key)
        if operation is None:
            messagebox.showerror("Error", "Unknown operation selected.")
            return

        try:
            values = [float(entry.get()) for entry in self.entries]
            result = operation.execute(*values)
        except ValueError as exc:
            messagebox.showerror("Error", str(exc))
            return
        except OverflowError as exc:
            messagebox.showerror("Error", f"Overflow: {exc}")
            return

        self.result_var.set(str(result))

    def _selected_key(self) -> str:
        label = self.operation_var.get()
        return self._label_to_key.get(label, "")


def main() -> None:
    root = tk.Tk()
    root.title("Scientific Calculator")
    root.resizable(False, False)

    style = ttk.Style()
    if "clam" in style.theme_names():
        style.theme_use("clam")

    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
