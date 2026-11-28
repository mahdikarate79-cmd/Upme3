"""نمونه برنامه ویندوزی با Tkinter.

این فایل یک برنامه ساده است که ورودی می‌گیرد، پردازشی روی آن انجام می‌دهد
و نتیجه را نشان می‌دهد. بخش «پردازش» را با منطق واقعی برنامه‌تان جایگزین کنید.
"""

import tkinter as tk
from tkinter import ttk, messagebox


def process(text: str) -> str:
    """منطق اصلی برنامه. اینجا را با کار واقعی خودتان جایگزین کنید."""
    return text.strip()[::-1]


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("نمونه برنامه")
        self.geometry("420x220")
        self.resizable(False, False)

        frame = ttk.Frame(self, padding=16)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="ورودی:").grid(row=0, column=0, sticky="w")
        self.input_var = tk.StringVar()
        entry = ttk.Entry(frame, textvariable=self.input_var, width=40)
        entry.grid(row=1, column=0, pady=(0, 10), sticky="we")
        entry.bind("<Return>", lambda _e: self.on_run())
        entry.focus_set()

        ttk.Button(frame, text="اجرا", command=self.on_run).grid(
            row=2, column=0, sticky="we"
        )

        ttk.Label(frame, text="نتیجه:").grid(row=3, column=0, sticky="w", pady=(10, 0))
        self.output_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.output_var, state="readonly", width=40).grid(
            row=4, column=0, sticky="we"
        )

        frame.columnconfigure(0, weight=1)

    def on_run(self) -> None:
        text = self.input_var.get()
        if not text.strip():
            messagebox.showwarning("خطا", "لطفاً یک ورودی وارد کنید.")
            return
        self.output_var.set(process(text))


if __name__ == "__main__":
    App().mainloop()
