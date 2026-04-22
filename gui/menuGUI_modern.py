#!/usr/bin/env python3
"""
Virtual Memory Management Simulator - Cyberpunk Tech UI
Modern futuristic design with cyan neon aesthetics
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
        self.root.geometry("920x820")
        self.root.resizable(False, False)
        self.root.configure(bg=DARK_BG)
        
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
                       borderwidth=2)
    
    def build_ui(self):
        """Build the cyberpunk UI"""
        
        # Main container
        main_container = tk.Frame(self.root, bg=DARK_BG)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # ============ TITLE SECTION ============
        title_frame = tk.Frame(main_container, bg=DARK_BG)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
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
        sep_line.pack(fill=tk.X, pady=(15, 0))
        
        # ============ INPUT SECTION (CARD 1) ============
        input_card = self.create_card(main_container, "📥 INPUT FILES")
        
        # Process List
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
        
        # Create grid for dropdowns
        grid_frame = tk.Frame(config_card, bg=CARD_BG)
        grid_frame.pack(fill=tk.X)
        
        # Fetch Policy
        self.create_dropdown(
            grid_frame,
            "Fetch Policy:",
            self.fetch_policy,
            ['DEMAND', 'PRE'],
            0
        )
        
        # Replacement Policy
        self.create_dropdown(
            grid_frame,
            "Replacement Policy:",
            self.replacement_policy,
            ['FIFO', 'LRU', 'CLOCK'],
            1
        )
        
        # Page Size
        self.create_dropdown(
            grid_frame,
            "Page Size:",
            self.page_size,
            ['1', '2', '4', '8', '16', '32'],
            2
        )
        
        # ============ ACTIONS SECTION (CARD 3) ============
        actions_card = self.create_card(main_container, "🎯 EXECUTE SIMULATION")
        
        button_frame = tk.Frame(actions_card, bg=CARD_BG)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=10)
        
        # Set Default Button
        default_btn = self.create_neon_button(
            button_frame,
            "↻  SET DEFAULT",
            self.set_default,
            bg_color=SECONDARY_COLOR,
            fg_color=TEXT_COLOR,
            hover_color="#1A5A7A"
        )
        default_btn.pack(side=tk.LEFT, padx=(0, 15), pady=10, fill=tk.BOTH, expand=True, ipadx=10, ipady=8)
        
        # Submit Button - PRIMARY ACTION
        submit_btn = self.create_neon_button(
            button_frame,
            "✓  START SIMULATION",
            self.submit,
            bg_color=ACCENT_COLOR,
            fg_color="#000000",
            hover_color=ACCENT_HOVER
        )
        submit_btn.pack(side=tk.LEFT, padx=(15, 0), pady=10, fill=tk.BOTH, expand=True, ipadx=10, ipady=8)
        
        # ============ STATUS/INFO SECTION ============
        info_frame = tk.Frame(main_container, bg=DARK_BG)
        info_frame.pack(fill=tk.X, pady=(20, 0))
        
        info_text = tk.Label(
            info_frame,
            text="» Press 'SET DEFAULT' to load pre-configured test files instantly",
            font=("Arial", 10, "italic"),
            fg=ACCENT_COLOR,
            bg=DARK_BG
        )
        info_text.pack(anchor=tk.W)
        
    def create_card(self, parent, title):
        """Create a cyberpunk card container with neon border"""
        card_outer = tk.Frame(parent, bg=ACCENT_COLOR, highlightthickness=0)
        card_outer.pack(fill=tk.X, pady=(0, 15))
        
        card = tk.Frame(card_outer, bg=CARD_BG, highlightthickness=0)
        card.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Card title with neon effect
        title_frame = tk.Frame(card, bg=CARD_BG)
        title_frame.pack(fill=tk.X, padx=20, pady=(12, 8))
        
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
        separator.pack(fill=tk.X, padx=20, pady=(0, 12))
        
        # Content frame
        content = tk.Frame(card, bg=CARD_BG)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
        
        return content
    
    def create_file_input(self, parent, label, default_path, browse_command):
        """Create a futuristic file input field"""
        row_frame = tk.Frame(parent, bg=CARD_BG)
        row_frame.pack(fill=tk.X, pady=(0, 14))
        
        # Label with neon color
        label_widget = tk.Label(
            row_frame,
            text=label,
            font=("Arial", 11, "bold"),
            fg=ACCENT_COLOR,
            bg=CARD_BG
        )
        label_widget.pack(anchor=tk.W, pady=(0, 8))
        
        # Input container with neon border
        input_container = tk.Frame(row_frame, bg=ACCENT_COLOR, highlightthickness=0)
        input_container.pack(fill=tk.X)
        
        # Inner frame for input
        input_frame = tk.Frame(input_container, bg=CARD_BG)
        input_frame.pack(fill=tk.X, padx=2, pady=2)
        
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
        entry.pack(fill=tk.BOTH, expand=True, padx=12, pady=10)
        
        # Store reference
        if label == "Process List:":
            self.plist_entry = entry
        else:
            self.ptrace_entry = entry
        
        # Browse button in same row
        browse_btn = self.create_neon_button(
            row_frame,
            "📁 BROWSE",
            browse_command,
            bg_color=NEON_ORANGE,
            fg_color="#FFFFFF",
            hover_color="#FF8C42"
        )
        browse_btn.pack(side=tk.RIGHT, padx=(15, 0), pady=(28, 0))
    
    def create_dropdown(self, parent, label, variable, options, col):
        """Create a cyberpunk dropdown field"""
        cell_frame = tk.Frame(parent, bg=CARD_BG)
        cell_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 20))
        
        # Label
        label_widget = tk.Label(
            cell_frame,
            text=label,
            font=("Arial", 10, "bold"),
            fg=ACCENT_COLOR,
            bg=CARD_BG
        )
        label_widget.pack(anchor=tk.W, pady=(0, 8))
        
        # Combobox with neon styling
        combo_frame = tk.Frame(cell_frame, bg=ACCENT_COLOR, highlightthickness=0)
        combo_frame.pack(fill=tk.X)
        
        combo_inner = tk.Frame(combo_frame, bg=CARD_BG)
        combo_inner.pack(fill=tk.X, padx=2, pady=2)
        
        combo = ttk.Combobox(
            combo_inner,
            textvariable=variable,
            values=options,
            state='readonly',
            font=("Courier", 10),
            width=14
        )
        combo.pack(fill=tk.X, padx=8, pady=6)
        
        # Custom styling for combobox
        combo_style = ttk.Style()
        combo_style.configure('TCombobox',
                             fieldbackground=DARK_BG,
                             background=DARK_BG,
                             foreground=ACCENT_COLOR)
        
    def create_neon_button(self, parent, text, command, bg_color, fg_color, hover_color):
        """Create a futuristic neon button"""
        # Outer neon border
        button_outer = tk.Frame(parent, bg=bg_color, highlightthickness=0)
        
        # Button with padding
        button_frame = tk.Frame(button_outer, bg=bg_color)
        button_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Actual button
        button = tk.Button(
            button_frame,
            text=text,
            command=command,
            font=("Arial", 11, "bold"),
            fg=fg_color,
            bg=bg_color,
            activebackground=hover_color,
            activeforeground=fg_color,
            relief=tk.FLAT,
            borderwidth=0,
            padx=20,
            pady=14,
            cursor="hand2"
        )
        button.pack(fill=tk.BOTH, expand=True)
        
        # Hover effects
        def on_enter(event):
            button.config(bg=hover_color)
            button_outer.config(bg=hover_color)
        
        def on_leave(event):
            button.config(bg=bg_color)
            button_outer.config(bg=bg_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        
        return button_outer
    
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
