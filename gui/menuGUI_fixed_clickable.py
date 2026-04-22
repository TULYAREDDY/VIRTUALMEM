#!/usr/bin/env python3
"""
Virtual Memory Management Simulator - Cyberpunk Tech UI (Fully Fixed & Clickable)
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import sys

# Cyberpunk Color Theme
DARK_BG = "#0A0E27"
CARD_BG = "#0F1C3F"
TEXT_COLOR = "#E0F7FF"
ACCENT_COLOR = "#00D9FF"
ACCENT_HOVER = "#00B8D4"
SECONDARY_COLOR = "#1A3A52"
NEON_ORANGE = "#FF6B35"

class CyberpunkMenuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title('Virtual Memory Management Simulator')
        self.root.configure(bg=DARK_BG)
        
        # Dynamic responsive sizing
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = max(800, int(screen_width * 0.85))
        window_height = 850
        x = int((screen_width / 2) - (window_width / 2))
        y = int((screen_height / 2) - (window_height / 2))
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.root.resizable(True, False)
        
        self.setup_styles()
        self.plist_path = './Data/plist.txt'
        self.ptrace_path = './Data/ptrace.txt'
        self.fetch_policy = tk.StringVar(value='DEMAND')
        self.replacement_policy = tk.StringVar(value='FIFO')
        self.page_size = tk.StringVar(value='2')
        self.build_ui()
        
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Cyberpunk.TCombobox',
                        background=CARD_BG,
                        foreground=TEXT_COLOR,
                        fieldbackground=CARD_BG,
                        borderwidth=1)
    
    def build_ui(self):
        main_container = tk.Frame(self.root, bg=DARK_BG)
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Title
        title_frame = tk.Frame(main_container, bg=DARK_BG)
        title_frame.pack(fill=tk.X, pady=(0, 15))
        tk.Label(title_frame, text="⚡ VIRTUAL MEMORY MANAGEMENT SIMULATOR ⚡", font=("Arial", 20, "bold"), fg=ACCENT_COLOR, bg=DARK_BG).pack(anchor=tk.W)
        tk.Label(title_frame, text=">> CONFIGURE SIMULATION PARAMETERS <<", font=("Arial", 9, "italic"), fg=SECONDARY_COLOR, bg=DARK_BG).pack(anchor=tk.W, pady=(8, 0))
        tk.Frame(title_frame, bg=ACCENT_COLOR, height=2).pack(fill=tk.X, pady=(12, 0))
        
        # Input Card
        input_card = self.create_card(main_container, "📥 INPUT FILES")
        self.create_file_input(input_card, "Process List:", self.plist_path, self.select_plist)
        self.create_file_input(input_card, "Process Trace:", self.ptrace_path, self.select_ptrace)
        
        # Config Card
        config_card = self.create_card(main_container, "⚙️ SIMULATION CONFIG")
        grid_frame = tk.Frame(config_card, bg=CARD_BG)
        grid_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        grid_frame.grid_columnconfigure((0,1,2), weight=1)
        self.create_dropdown(grid_frame, "Fetch Policy:", self.fetch_policy, ['DEMAND', 'PRE'], 0, 0)
        self.create_dropdown(grid_frame, "Replacement Policy:", self.replacement_policy, ['FIFO', 'LRU', 'CLOCK'], 0, 1)
        self.create_dropdown(grid_frame, "Page Size:", self.page_size, ['1', '2', '4', '8', '16', '32'], 0, 2)
        
        # Actions Card
        actions_card = self.create_card(main_container, "🎯 EXECUTE SIMULATION")
        button_frame = tk.Frame(actions_card, bg=CARD_BG)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        button_frame.grid_columnconfigure((0,1), weight=1)
        self.create_simple_button(button_frame, "↻ SET DEFAULT", self.set_default, SECONDARY_COLOR, TEXT_COLOR, "#1A5A7A").grid(row=0, column=0, padx=(0,8), pady=10, sticky="ew")
        self.create_simple_button(button_frame, "✓ START SIMULATION", self.submit, ACCENT_COLOR, "#000000", ACCENT_HOVER).grid(row=0, column=1, padx=(8,0), pady=10, sticky="ew")
        
        # Info
        tk.Label(main_container, text="» Press 'SET DEFAULT' to load pre-configured test files instantly", font=("Arial", 10, "italic"), fg=ACCENT_COLOR, bg=DARK_BG).pack(anchor=tk.W, pady=(15, 0))
        
    def create_card(self, parent, title):
        card_outer = tk.Frame(parent, bg=ACCENT_COLOR)
        card_outer.pack(fill=tk.X, pady=(0,12))
        card = tk.Frame(card_outer, bg=CARD_BG)
        card.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        title_frame = tk.Frame(card, bg=CARD_BG)
        title_frame.pack(fill=tk.X, padx=15, pady=(10,6))
        tk.Label(title_frame, text=title, font=("Arial", 11, "bold"), fg=ACCENT_COLOR, bg=CARD_BG).pack(anchor=tk.W)
        tk.Frame(card, bg=ACCENT_COLOR, height=1).pack(fill=tk.X, padx=15, pady=(0,10))
        content = tk.Frame(card, bg=CARD_BG)
        content.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0,12))
        return content
    
    def create_file_input(self, parent, label, default_path, callback):
        row_frame = tk.Frame(parent, bg=CARD_BG)
        row_frame.pack(fill=tk.X, pady=(0,12))
        tk.Label(row_frame, text=label, font=("Arial", 11, "bold"), fg=ACCENT_COLOR, bg=CARD_BG).pack(anchor=tk.W, pady=(0,6))
        input_container = tk.Frame(row_frame, bg=ACCENT_COLOR)
        input_container.pack(fill=tk.X)
        input_frame = tk.Frame(input_container, bg=CARD_BG)
        input_frame.pack(fill=tk.X, padx=1, pady=1)
        entry = tk.Entry(input_frame, font=("Courier", 10), fg=ACCENT_COLOR, bg=DARK_BG, insertbackground=ACCENT_COLOR, relief=tk.FLAT, borderwidth=0)
        entry.insert(0, default_path)
        entry.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)
        if label.endswith("List:"):
            self.plist_entry = entry
        else:
            self.ptrace_entry = entry
        self.create_simple_button(row_frame, "📁 BROWSE", callback, NEON_ORANGE, "#FFFFFF", "#FF8C42").pack(side=tk.RIGHT, padx=(10,0), pady=(20,0))
    
    def create_dropdown(self, parent, label, var, options, row, col):
        cell_frame = tk.Frame(parent, bg=CARD_BG)
        cell_frame.grid(row=row, column=col, padx=5, pady=5, sticky="ew")
        tk.Label(cell_frame, text=label, font=("Arial", 10, "bold"), fg=ACCENT_COLOR, bg=CARD_BG).pack(anchor=tk.W, pady=(0,6))
        combo_frame = tk.Frame(cell_frame, bg=ACCENT_COLOR)
        combo_frame.pack(fill=tk.X)
        combo_inner = tk.Frame(combo_frame, bg=CARD_BG)
        combo_inner.pack(fill=tk.X, padx=1, pady=1)
        combo = ttk.Combobox(combo_inner, textvariable=var, values=options, state='readonly', font=("Courier", 10), width=12)
        combo.pack(fill=tk.X, padx=8, pady=6)
    
    def create_simple_button(self, parent, text, command, bg_color, fg_color, hover_color):
        btn = tk.Button(parent, text=text, command=command, font=("Arial", 11, "bold"), fg=fg_color, bg=bg_color, 
                        activebackground=hover_color, activeforeground=fg_color, relief='solid', bd=2, padx=20, pady=12, cursor="hand2")
        def on_enter(e):
            btn.config(bg=hover_color)
        def on_leave(e):
            btn.config(bg=bg_color)
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        return btn
    
    def select_plist(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")], title="Select Process List File")
        if file_path.endswith('.txt'):
            self.plist_path = file_path
            self.plist_entry.delete(0, tk.END)
            self.plist_entry.insert(0, file_path)
        else:
            messagebox.showwarning("Invalid File", "Please choose a .txt file!")
    
    def select_ptrace(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")], title="Select Process Trace File")
        if file_path.endswith('.txt'):
            self.ptrace_path = file_path
            self.ptrace_entry.delete(0, tk.END)
            self.ptrace_entry.insert(0, file_path)
        else:
            messagebox.showwarning("Invalid File", "Please choose a .txt file!")
    
    def set_default(self):
        self.plist_path = './Data/plist.txt'
        self.ptrace_path = './Data/ptrace.txt'
        self.fetch_policy.set('DEMAND')
        self.replacement_policy.set('FIFO')
        self.page_size.set('2')
        self.plist_entry.delete(0, tk.END)
        self.plist_entry.insert(0, self.plist_path)
        self.ptrace_entry.delete(0, tk.END)
        self.ptrace_entry.insert(0, self.ptrace_path)
        messagebox.showinfo("⚡ Success", "Default values loaded!")
    
    def submit(self):
        plist_path = self.plist_entry.get()
        ptrace_path = self.ptrace_entry.get()
        fetch_policy = self.fetch_policy.get()
        replacement_policy = self.replacement_policy.get()
        page_size = self.page_size.get()
        
        if not all([plist_path.endswith('.txt'), ptrace_path.endswith('.txt'), os.path.isfile(plist_path), os.path.isfile(ptrace_path), fetch_policy, replacement_policy, page_size]):
            messagebox.showerror("❌ Error", "Please fill all fields with valid .txt files!")
            return
        
        output = f"{fetch_policy} {replacement_policy} {plist_path} {ptrace_path} {page_size}"
        print(output, end='', flush=True)
        sys.stdout.flush()
        messagebox.showinfo("✓ SIMULATION STARTING", "Simulation parameters submitted!\nCheck terminal for progress.")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = CyberpunkMenuGUI(root)
    root.mainloop()

