#!/usr/bin/env python3
"""
Virtual Memory Management Simulator - Cyberpunk Tech UI (Fixed Layout)
Modern futuristic design with responsive layout - no overflow on narrow screens
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import sys

# Cyberpunk Color Theme
DARK_BG = "#0A0E27"          # Deep space black
CARD_BG = "#0F1C3F"          # Dark blue
TEXT_COLOR = "#E0F7FF"       # Cyan white
ACCENT_COLOR = "#00D9FF"     # Bright cyan
ACCENT_HOVER = "#00B8D4"     # Darker cyan
BORDER_COLOR = "#00D9FF"     # Cyan border
SECONDARY_COLOR = "#1A3A52"  # Dark blue-grey
NEON_ORANGE = "#FF6B35"      # Secondary neon orange

class CyberpunkMenuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title('Virtual Memory Management Simulator')
        self.root.configure(bg=DARK_BG)
        
        # Dynamic sizing - responsive to screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = max(800, int(screen_width * 0.85))
        window_height = min(850, int(screen_height * 0.85))
        
        x_cordinate = int((screen_width / 2) - (window_width / 2))
        y_cordinate = int((screen_height / 2) - (window_height / 2))
        self.root.geometry(f"{window_width}x{window_height}+{x_cordinate}+{y_cordinate}")
        self.root.resizable(True, False)  # Allow width resize if needed
        
        # Configure styles
        self.setup_styles()
        
        # Global variables
        self.plist_path = './Data/plist.txt'
        self.ptrace_path = './Data/ptrace.txt'
        self.fetch_policy = tk.StringVar(value='DEMAND')
        self.replacement_policy = tk.StringVar(value='FIFO')
        self.page_size = tk.StringVar(value='2')
        
        # Build UI
        self.build_ui()
        
    def setup_styles(self):
        """Configure ttk styles for cyberpunk look"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure combobox with custom style
        style.configure('Cyberpunk.TCombobox',
                       background=CARD_BG,
                       foreground=TEXT_COLOR,
                       fieldbackground=CARD_BG,
                       borderwidth=1)
    
    def build_ui(self):
        """Build the cyberpunk UI - responsive layout"""
        
        # Main container
        main_container = tk.Frame(self.root, bg=DARK_BG)
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)  # Reduced padding
        
        # ============ TITLE SECTION ============
        title_frame = tk.Frame(main_container, bg=DARK_BG)
        title_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Main title with glow effect
        title = tk.Label(
            title_frame,
            text="⚡ VIRTUAL MEMORY MANAGEMENT SIMULATOR ⚡",
            font=("Arial", 20, "bold"),
            fg=ACCENT_COLOR,
            bg=DARK_BG
        )
        title.pack(anchor=tk.W)
        
        subtitle = tk.Label(
            title_frame,
            text=">> CONFIGURE SIMULATION PARAMETERS <<",
            font=("Arial", 9, "italic"),
            fg=SECONDARY_COLOR,
            bg=DARK_BG
        )
        subtitle.pack(anchor=tk.W, pady=(8, 0))
        
        # Decorative line
        sep_line = tk.Frame(title_frame, bg=ACCENT_COLOR, height=2)
        sep_line.pack(fill=tk.X, pady=(12, 0))
        
        # ============ INPUT SECTION (CARD 1) ============
        input_card = self.create_card(main_container, "📥 INPUT FILES")
        
        # Process List - reduced padding
        self.create_file_input(
            input_card,
            "Process List:",
            self.plist_path,
            self.select_plist
        )
        
        # Process Trace
        self.create_file_input(
            input_card,
            "Process Trace:",
            self.ptrace_path,
            self.select_ptrace
        )
        
        # ============ CONFIGURATION SECTION (CARD 2) ============
        config_card = self.create_card(main_container, "⚙️  SIMULATION CONFIG")
        
        # Grid for dropdowns - fixed columns for responsiveness
        grid_frame = tk.Frame(config_card, bg=CARD_BG)
        grid_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        grid_frame.grid_columnconfigure(0, weight=1)
        grid_frame.grid_columnconfigure(1, weight=1)
        grid_frame.grid_columnconfigure(2, weight=1)
        grid_frame.grid_rowconfigure(0, weight=1)
        
        # Fetch Policy
        self.create_dropdown(
            grid_frame,
            "Fetch Policy:",
            self.fetch_policy,
            ['DEMAND', 'PRE'],
            0, 0
        )
        
        # Replacement Policy
        self.create_dropdown(
            grid_frame,
            "Replacement Policy:",
            self.replacement_policy,
            ['FIFO', 'LRU', 'CLOCK'],
            0, 1
        )
        
        # Page Size
        self.create_dropdown(
            grid_frame,
            "Page Size:",
            self.page_size,
            ['1', '2', '4', '8', '16', '32'],
            0, 2
        )
        
        # ============ ACTIONS SECTION (CARD 3) ============
        actions_card = self.create_card(main_container, "🎯 EXECUTE SIMULATION")
        
        button_frame = tk.Frame(actions_card, bg=CARD_BG)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)
        
        # Set Default Button
        default_btn = self.create_neon_button(
            button_frame,
            "↻  SET DEFAULT",
            self.set_default,
            bg_color=SECONDARY_COLOR,
            fg_color=TEXT_COLOR,
            hover_color="#1A5A7A"
        )
        default_btn.grid(row=0, column=0, padx=(0, 8), pady=10, sticky="ew")
        
        # Submit Button - PRIMARY ACTION
        submit_btn = self.create_neon_button(
            button_frame,
            "✓  START SIMULATION",
            self.submit,
            bg_color=ACCENT_COLOR,
            fg_color="#000000",
            hover_color=ACCENT_HOVER
        )
        submit_btn.grid(row=0, column=1, padx=(8, 0), pady=10, sticky="ew")
        
        # ============ STATUS/INFO SECTION ============
        info_frame = tk.Frame(main_container, bg=DARK_BG)
        info_frame.pack(fill=tk.X, pady=(15, 0))
        
        info_text = tk.Label(
            info_frame,
            text="» Press 'SET DEFAULT' to load pre-configured test files instantly",
            font=("Arial", 10, "italic"),
            fg=ACCENT_COLOR,
            bg=DARK_BG
        )
        info_text.pack(anchor=tk.W)
        
    def create_card(self, parent, title):
        """Create a cyberpunk card container - reduced padding"""
        card_outer = tk.Frame(parent, bg=ACCENT_COLOR, highlightthickness=0)
        card_outer.pack(fill=tk.X, pady=(0, 12))
        
        card = tk.Frame(card_outer, bg=CARD_BG, highlightthickness=0)
        card.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        
        # Card title with neon effect
        title_frame = tk.Frame(card, bg=CARD_BG)
        title_frame.pack(fill=tk.X, padx=15, pady=(10, 6))  # Reduced
        
        title_label = tk.Label(
            title_frame,
            text=title,
            font=("Arial", 11, "bold"),
            fg=ACCENT_COLOR,
            bg=CARD_BG
        )
        title_label.pack(anchor=tk.W)
        
        # Separator line
        separator = tk.Frame(card, bg=ACCENT_COLOR, height=1)
        separator.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        # Content frame
        content = tk.Frame(card, bg=CARD_BG)
        content.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 12))
        
        return content
    
    def create_file_input(self, parent, label, default_path, browse_command):
        """Create a futuristic file input field - adjusted padding"""
        row_frame = tk.Frame(parent, bg=CARD_BG)
        row_frame.pack(fill=tk.X, pady=(0, 12))
        
        # Label with neon color
        label_widget = tk.Label(
            row_frame,
            text=label,
            font=("Arial", 11, "bold"),
            fg=ACCENT_COLOR,
            bg=CARD_BG
        )
        label_widget.pack(anchor=tk.W, pady=(0, 6))
        
        # Input container with neon border
        input_container = tk.Frame(row_frame, bg=ACCENT_COLOR, highlightthickness=0)
        input_container.pack(fill=tk.X)
        
        # Inner frame for input
        input_frame = tk.Frame(input_container, bg=CARD_BG)
        input_frame.pack(fill=tk.X, padx=1, pady=1)
        
        # Entry field
        entry = tk.Entry(
            input_frame,
            font=("Courier", 10),
            fg=ACCENT_COLOR,
            bg=DARK_BG,
            insertbackground=ACCENT_COLOR,
            relief=tk.FLAT,
            borderwidth=0
        )
        entry.insert(0, default_path)
        entry.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)
        
        # Store reference
        if label == "Process List:":
            self.plist_entry = entry
        else:
            self.ptrace_entry = entry
        
        # Browse button - adjusted pady
        browse_btn = self.create_neon_button(
            row_frame,
            "📁 BROWSE",
            browse_command,
            bg_color=NEON_ORANGE,
            fg_color="#FFFFFF",
            hover_color="#FF8C42"
        )
        browse_btn.pack(side=tk.RIGHT, padx=(10, 0), pady=(20, 0))
    
    def create_dropdown(self, parent, label, variable, options, row, col):
        """Create a cyberpunk dropdown field - grid positioned"""
        cell_frame = tk.Frame(parent, bg=CARD_BG)
        cell_frame.grid(row=row, column=col, padx=5, pady=5, sticky="ew")
        
        # Label
        label_widget = tk.Label(
            cell_frame,
            text=label,
            font=("Arial", 10, "bold"),
            fg=ACCENT_COLOR,
            bg=CARD_BG
        )
        label_widget.pack(anchor=tk.W, pady=(0, 6))
        
        # Combobox with neon styling
        combo_frame = tk.Frame(cell_frame, bg=ACCENT_COLOR, highlightthickness=0)
        combo_frame.pack(fill=tk.X)
        
        combo_inner = tk.Frame(combo_frame, bg=CARD_BG)
        combo_inner.pack(fill=tk.X, padx=1, pady=1)
        
        combo = ttk.Combobox(
            combo_inner,
            textvariable=variable,
            values=options,
            state='readonly',
            font=("Courier", 10),
            width=12  # Slightly reduced
        )
        combo.pack(fill=tk.X, padx=8, pady=6)
    
    def create_neon_button(self, parent, text, command, bg_color, fg_color, hover_color):
        """Create a futuristic neon button - smaller padding"""
        # Outer neon border
        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 11, "bold"),
            fg=fg_color,
            bg=bg_color,
            activebackground=hover_color,
            activeforeground=fg_color,
            relief='solid',
            bd=2,
            padx=20,
            pady=12,
            cursor="hand2"
        )
        
        # Hover effects
        def on_enter(event):
            button.config(bg=hover_color)
        
        def on_leave(event):
            button.config(bg=bg_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        
        return button
    
    def select_plist(self):
        """Browse for process list file"""
        file_path = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Select Process List File"
        )
        if file_path and file_path.endswith('.txt'):
            self.plist_path = file_path
            self.plist_entry.delete(0, tk.END)
            self.plist_entry.insert(0, file_path)
        else:
            messagebox.showwarning("Invalid File", "Please choose a .txt file!")
    
    def select_ptrace(self):
        """Browse for process trace file"""
        file_path = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Select Process Trace File"
        )
        if file_path and file_path.endswith('.txt'):
            self.ptrace_path = file_path
            self.ptrace_entry.delete(0, tk.END)
            self.ptrace_entry.insert(0, file_path)
        else:
            messagebox.showwarning("Invalid File", "Please choose a .txt file!")
    
    def set_default(self):
        """Set default values"""
        self.plist_path = './Data/plist.txt'
        self.ptrace_path = './Data/ptrace.txt'
        self.fetch_policy.set('DEMAND')
        self.replacement_policy.set('FIFO')
        self.page_size.set('2')
        
        self.plist_entry.delete(0, tk.END)
        self.plist_entry.insert(0, self.plist_path)
        self.ptrace_entry.delete(0, tk.END)
        self.ptrace_entry.insert(0, self.ptrace_path)
        
        messagebox.showinfo("⚡ Success", "Default values loaded! Ready to simulate.")
    
    def submit(self):
        """Validate and submit - PRIMARY ACTION BUTTON"""
        plist_path = self.plist_entry.get()
        ptrace_path = self.ptrace_entry.get()
        fetch_policy = self.fetch_policy.get()
        replacement_policy = self.replacement_policy.get()
        page_size = self.page_size.get()
        
        # Validation
        if not plist_path or not plist_path.endswith('.txt'):
            messagebox.showerror("❌ Error", "Invalid process list file!")
            return
        
        if not ptrace_path or not ptrace_path.endswith('.txt'):
            messagebox.showerror("❌ Error", "Invalid process trace file!")
            return
        
        if not os.path.isfile(plist_path):
            messagebox.showerror("❌ Error", f"Process list file not found:\n{plist_path}")
            return
        
        if not os.path.isfile(ptrace_path):
            messagebox.showerror("❌ Error", f"Process trace file not found:\n{ptrace_path}")
            return
        
        if not fetch_policy or not replacement_policy or not page_size:
            messagebox.showerror("❌ Error", "Please select all parameters!")
            return
        
        # Output in format expected by driver.py
        output = f"{fetch_policy} {replacement_policy} {plist_path} {ptrace_path} {page_size}"
        print(output, end='', flush=True)
        sys.stdout.flush()
        
        # Show confirmation
        messagebox.showinfo(
            "✓ SIMULATION STARTING",
            f"Fetch Policy: {fetch_policy}\n"
            f"Replacement: {replacement_policy}\n"
            f"Page Size: {page_size} bytes\n\n"
            "Initializing simulation..."
        )
        
        self.root.destroy()

def main():
    root = tk.Tk()
    app = CyberpunkMenuGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

