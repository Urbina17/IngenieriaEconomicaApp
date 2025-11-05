import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
import pandas as pd

class LabeledEntry(ctk.CTkFrame):
    def __init__(self, master, label_text, **kwargs):
        super().__init__(master, **kwargs)
        self.label = ctk.CTkLabel(self, text=label_text)
        self.label.pack(side='top', anchor='w')
        self.entry = ctk.CTkEntry(self, width=160)
        self.entry.pack(side='top', fill='x', padx=2, pady=4)

    def get(self):
        return self.entry.get()

    def set(self, value):
        self.entry.delete(0, 'end')
        self.entry.insert(0, str(value))

class ResultArea(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        # Larger text area and font for readability
        self.text = tk.Text(self, height=18, wrap='word', font=('Consolas', 13))
        self.text.pack(side='top', fill='both', expand=True, padx=6, pady=6)
        self._table_frame = None

    def set_text(self, txt):
        self.text.delete('1.0', 'end')
        self.text.insert('1.0', txt)

    def show_dataframe(self, df: pd.DataFrame):
        # destroy previous table
        if self._table_frame:
            self._table_frame.destroy()
        frame = tk.Frame(self)
        frame.pack(side='bottom', fill='both', expand=True, padx=6, pady=6)
        self._table_frame = frame

        cols = list(df.columns)
        tree = ttk.Treeview(frame, columns=cols, show='headings', height=8)
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=140, anchor='center')
        for _, row in df.iterrows():
            tree.insert('', 'end', values=list(row))
        tree.pack(side='left', fill='both', expand=True)
        # add scrollbar
        sb = ttk.Scrollbar(frame, orient='vertical', command=tree.yview)
        tree.configure(yscroll=sb.set)
        sb.pack(side='right', fill='y')
