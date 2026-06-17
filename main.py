import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
from lexer import LexicalAnalyzer
from utils import TokenType

# Set window themes
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class ModernLexerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CS3510 - Lexical Analyzer Engine Studio")
        self.geometry("1280Screen" if self.winfo_screenwidth() < 1300 else "1300x750")
        
        # Grid Configuration Layout
        self.grid_columnconfigure(0, weight=1, minsize=450)
        self.grid_columnconfigure(1, weight=1, minsize=400)
        self.grid_columnconfigure(2, weight=1, minsize=400)
        self.grid_rowconfigure(0, weight=1)

        # ---------------------------------------------------------------------
        # LEFT COLUMN PANEL: Editor Source Workspace
        # ---------------------------------------------------------------------
        left_panel = ctk.CTkFrame(self, corner_radius=10)
        left_panel.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        left_panel.grid_rowconfigure(1, weight=1)
        left_panel.grid_columnconfigure(0, weight=1)

        editor_lbl = ctk.CTkLabel(left_panel, text="Source Code Input Window", font=ctk.CTkFont(size=16, weight="bold"))
        editor_lbl.grid(row=0, column=0, padx=15, pady=(10, 5), sticky="w")

        self.editor_txt = ctk.CTkTextbox(left_panel, font=ctk.CTkFont(family="Consolas", size=13), undo=True)
        self.editor_txt.grid(row=1, column=0, padx=15, pady=5, sticky="nsew")
        
        # Control Action Buttons Row Setup
        btn_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        btn_frame.grid(row=2, column=0, padx=15, pady=15, sticky="ew")
        btn_frame.grid_columnconfigure((0, 1, 2), weight=1, uniform="buttons")

        load_btn = ctk.CTkButton(btn_frame, text="Import Code File", command=self.load_file_action, fg_color="#2c3e50", hover_color="#34495e")
        load_btn.grid(row=0, column=0, padx=4, pady=0, sticky="ew")

        clear_btn = ctk.CTkButton(btn_frame, text="Clear Canvas", command=self.clear_all, fg_color="#c0392b", hover_color="#e74c3c")
        clear_btn.grid(row=0, column=1, padx=4, pady=0, sticky="ew")

        analyze_btn = ctk.CTkButton(btn_frame, text="Run Analysis", command=self.execute_lexical_analysis, fg_color="#27ae60", hover_color="#2ecc71")
        analyze_btn.grid(row=0, column=2, padx=4, pady=0, sticky="ew")

        # ---------------------------------------------------------------------
        # CENTER COLUMN PANEL: Token Flow Stream View
        # ---------------------------------------------------------------------
        center_panel = ctk.CTkFrame(self, corner_radius=10)
        center_panel.grid(row=0, column=1, padx=10, pady=15, sticky="nsew")
        center_panel.grid_rowconfigure(1, weight=1)
        center_panel.grid_columnconfigure(0, weight=1)

        token_lbl = ctk.CTkLabel(center_panel, text="Generated Token Stream Output", font=ctk.CTkFont(size=16, weight="bold"))
        token_lbl.grid(row=0, column=0, padx=15, pady=(10, 5), sticky="w")

        # Table Wrapper Container System using Tkinter Standard Component
        tree_frame = ctk.CTkFrame(center_panel)
        tree_frame.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")
        
        self.token_listbox = tk.Listbox(
            tree_frame, bg="#242424", fg="#ffffff", selectbackground="#1f538d",
            font=("Consolas", 11), borderwidth=0, highlightthickness=0
        )
        self.token_listbox.pack(side="left", fill="both", expand=True)
        
        scroll = ctk.CTkScrollbar(tree_frame, command=self.token_listbox.yview)
        scroll.pack(side="right", fill="y")
        self.token_listbox.config(yscrollcommand=scroll.set)

        # ---------------------------------------------------------------------
        # RIGHT COLUMN PANEL: Symbol Table & Diagnostic Error Messages
        # ---------------------------------------------------------------------
        right_panel = ctk.CTkFrame(self, corner_radius=10)
        right_panel.grid(row=0, column=2, padx=15, pady=15, sticky="nsew")
        right_panel.grid_rowconfigure((1, 3), weight=1)
        right_panel.grid_columnconfigure(0, weight=1)

        sym_lbl = ctk.CTkLabel(right_panel, text="Symbol Table Registry", font=ctk.CTkFont(size=16, weight="bold"))
        sym_lbl.grid(row=0, column=0, padx=15, pady=(10, 5), sticky="w")

        self.symbol_txt = ctk.CTkTextbox(right_panel, font=ctk.CTkFont(family="Consolas", size=12), state="disabled")
        self.symbol_txt.grid(row=1, column=0, padx=15, pady=5, sticky="nsew")

        err_lbl = ctk.CTkLabel(right_panel, text="Diagnostic Error Engine Logging", font=ctk.CTkFont(size=16, weight="bold"), text_color="#e74c3c")
        err_lbl.grid(row=2, column=0, padx=15, pady=(10, 5), sticky="w")

        self.error_txt = ctk.CTkTextbox(right_panel, font=ctk.CTkFont(family="Consolas", size=12), text_color="#e74c3c", state="disabled")
        self.error_txt.grid(row=3, column=0, padx=15, pady=(5, 15), sticky="nsew")

    def load_file_action(self):
        file_path = filedialog.askopenfilename(filetypes=[("Source Files", "*.txt *.c *.cpp *.java *.py"), ("All Files", "*.*")])
        if file_path:
            with open(file_path, "r") as file:
                content = file.read()
                self.editor_txt.delete("1.0", tk.END)
                self.editor_txt.insert("1.0", content)

    def clear_all(self):
        self.editor_txt.delete("1.0", tk.END)
        self.token_listbox.delete(0, tk.END)
        self.update_textbox(self.symbol_txt, "")
        self.update_textbox(self.error_txt, "")

    def update_textbox(self, widget, text):
        widget.configure(state="normal")
        widget.delete("1.0", tk.END)
        widget.insert("1.0", text)
        widget.configure(state="disabled")

    def execute_lexical_analysis(self):
        source_code = self.editor_txt.get("1.0", tk.END).strip()
        if not source_code:
            messagebox.showwarning("Empty Workspace", "Please paste or import source code snippets to parse.")
            return

        # Core Parsing Pipeline Call Execution
        analyzer = LexicalAnalyzer(source_code)
        tokens = analyzer.tokenize()

        # Render Token Stream
        self.token_listbox.delete(0, tk.END)
        error_logs = []
        
        for tok in tokens:
            if tok.type == TokenType.ERROR:
                error_logs.append(f"[Line {tok.line}, Col {tok.column}] -> {tok.error_msg}")
                display_str = f"❌ ERROR: '{tok.value}'"
            else:
                display_str = f"<{tok.type.value}, \"{tok.value}\">"
            
            # Formatted padding spacing layout format
            self.token_listbox.insert(tk.END, f" Line {tok.line:02d}:{tok.column:02d}  │  {display_str}")

        # Render Inferred Symbol Table Values
        sym_table_data = analyzer.symbol_table.get_all()
        sym_display = f"{'Lexeme/ID':<15}│ {'Data Type':<10}│ {'Scope':<10}│ {'LineDeclared'}\n"
        sym_display += "─" * 55 + "\n"
        for lexeme, metadata in sym_table_data.items():
            sym_display += f"{lexeme:<15}│ {metadata['type']:<10}│ {metadata['scope']:<10}│ {metadata['line_declared']}\n"
        
        self.update_textbox(self.symbol_txt, sym_display)

        # Render Error Diagnostic Logs
        if error_logs:
            self.update_textbox(self.error_txt, "\n".join(error_logs))
        else:
            self.update_textbox(self.error_txt, "✅ Lexical Evaluation Successful. 0 Errors found.")

if __name__ == "__main__":
    app = ModernLexerApp()
    app.mainloop()