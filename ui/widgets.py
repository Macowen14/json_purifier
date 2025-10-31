import customtkinter as ctk
from tkinter import ttk
import json
from utils.table_formatter import TableFormatter

class JSONTreeView(ctk.CTkFrame):
    def __init__(self, parent, json_handler):
        super().__init__(parent, corner_radius=0)
        self.json_handler = json_handler
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Create treeview with scrollbar
        self.tree_frame = ctk.CTkFrame(self, corner_radius=0)
        self.tree_frame.grid(row=0, column=0, sticky="nsew")
        self.tree_frame.grid_columnconfigure(0, weight=1)
        self.tree_frame.grid_rowconfigure(0, weight=1)
        
        # Treeview (using ttk for native tree widget)
        self.tree = ttk.Treeview(self.tree_frame)
        self.tree.grid(row=0, column=0, sticky="nsew")
        
        # Scrollbar for treeview
        self.scrollbar = ctk.CTkScrollbar(self.tree_frame, command=self.tree.yview)
        self.scrollbar.grid(row=0, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        
    def display_json(self, data):
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        self.tree["columns"] = ("value", "type")
        self.tree.heading("#0", text="Key")
        self.tree.heading("value", text="Value")
        self.tree.heading("type", text="Type")
        
        self.tree.column("#0", width=200)
        self.tree.column("value", width=300)
        self.tree.column("type", width=100)
        
        # Check if data is JSON serializable
        is_serializable, error = self.json_handler.is_json_serializable(data)
        if not is_serializable:
            self.tree.insert("", "end", text="Error", values=(f"Data not JSON serializable: {error}", "Error"))
            return
            
        self._populate_tree("", data)
        
    def _populate_tree(self, parent, data):
        if isinstance(data, dict):
            for key, value in data.items():
                if isinstance(value, (dict, list)):
                    node = self.tree.insert(parent, "end", text=str(key), values=("", type(value).__name__))
                    self._populate_tree(node, value)
                else:
                    self.tree.insert(parent, "end", text=str(key), values=(str(value), type(value).__name__))
        elif isinstance(data, list):
            for i, value in enumerate(data):
                if isinstance(value, (dict, list)):
                    node = self.tree.insert(parent, "end", text=f"[{i}]", values=("", type(value).__name__))
                    self._populate_tree(node, value)
                else:
                    self.tree.insert(parent, "end", text=f"[{i}]", values=(str(value), type(value).__name__))

class JSONTableView(ctk.CTkFrame):
    def __init__(self, parent, json_handler, table_formatter):
        super().__init__(parent, corner_radius=0)
        self.json_handler = json_handler
        self.table_formatter = table_formatter
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Search frame
        self.search_frame = ctk.CTkFrame(self)
        self.search_frame.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        self.search_frame.grid_columnconfigure(1, weight=1)
        
        self.search_label = ctk.CTkLabel(self.search_frame, text="Search:")
        self.search_label.grid(row=0, column=0, padx=5, pady=5)
        
        self.search_entry = ctk.CTkEntry(self.search_frame, placeholder_text="Enter search term...")
        self.search_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        
        self.search_btn = ctk.CTkButton(
            self.search_frame, 
            text="Filter", 
            command=self.filter_data,
            width=80
        )
        self.search_btn.grid(row=0, column=2, padx=5, pady=5)
        
        self.clear_btn = ctk.CTkButton(
            self.search_frame, 
            text="Clear", 
            command=self.clear_filter,
            width=80
        )
        self.clear_btn.grid(row=0, column=3, padx=5, pady=5)
        
        # Text widget for table display
        self.text_widget = ctk.CTkTextbox(self, font=("Consolas", 11), wrap="none")
        self.text_widget.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        
        self.current_data = None
        
    def display_json(self, data):
        self.current_data = data
        table_text = self.table_formatter.format_as_table(data)
        self.text_widget.delete("1.0", "end")
        self.text_widget.insert("1.0", table_text)
        
    def filter_data(self):
        if not self.current_data:
            return
            
        search_term = self.search_entry.get().strip()
        if not search_term:
            self.display_json(self.current_data)
            return
            
        filtered_data = self.json_handler.filter_json(self.current_data, search_term, case_sensitive=False)
        if filtered_data:
            table_text = self.table_formatter.format_as_table(filtered_data)
            self.text_widget.delete("1.0", "end")
            self.text_widget.insert("1.0", f"Filtered results for '{search_term}':\n\n{table_text}")
        else:
            self.text_widget.delete("1.0", "end")
            self.text_widget.insert("1.0", f"No results found for '{search_term}'")
            
    def clear_filter(self):
        self.search_entry.delete(0, "end")
        if self.current_data:
            self.display_json(self.current_data)

class JSONTextView(ctk.CTkFrame):
    def __init__(self, parent, json_handler):
        super().__init__(parent, corner_radius=0)
        self.json_handler = json_handler
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Toolbar
        self.toolbar = ctk.CTkFrame(self)
        self.toolbar.grid(row=0, column=0, sticky="ew", padx=10, pady=5)
        
        self.prettify_btn = ctk.CTkButton(
            self.toolbar, 
            text="Prettify", 
            command=self.prettify_json,
            width=80
        )
        self.prettify_btn.pack(side="left", padx=5)
        
        self.minify_btn = ctk.CTkButton(
            self.toolbar, 
            text="Minify", 
            command=self.minify_json,
            width=80
        )
        self.minify_btn.pack(side="left", padx=5)
        
        self.copy_btn = ctk.CTkButton(
            self.toolbar, 
            text="Copy", 
            command=self.copy_json,
            width=80
        )
        self.copy_btn.pack(side="left", padx=5)
        
        self.validate_btn = ctk.CTkButton(
            self.toolbar, 
            text="Validate", 
            command=self.validate_json,
            width=80
        )
        self.validate_btn.pack(side="left", padx=5)
        
        # Text widget for JSON display
        self.text_widget = ctk.CTkTextbox(self, font=("Consolas", 12))
        self.text_widget.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        
    def display_json(self, data):
        formatted_json = self.json_handler.prettify_json(data)
        self.text_widget.delete("1.0", "end")
        self.text_widget.insert("1.0", formatted_json)
        
    def prettify_json(self):
        try:
            current_text = self.text_widget.get("1.0", "end-1c")
            is_valid, error, parsed_data = self.json_handler.validate_json(current_text)
            if is_valid:
                formatted_json = self.json_handler.prettify_json(parsed_data)
                self.text_widget.delete("1.0", "end")
                self.text_widget.insert("1.0", formatted_json)
            else:
                self.text_widget.delete("1.0", "end")
                self.text_widget.insert("1.0", f"Invalid JSON: {error}")
        except Exception as e:
            self.text_widget.delete("1.0", "end")
            self.text_widget.insert("1.0", f"Error: {str(e)}")
            
    def minify_json(self):
        try:
            current_text = self.text_widget.get("1.0", "end-1c")
            is_valid, error, parsed_data = self.json_handler.validate_json(current_text)
            if is_valid:
                minified_json = self.json_handler.minify_json(parsed_data)
                self.text_widget.delete("1.0", "end")
                self.text_widget.insert("1.0", minified_json)
            else:
                self.text_widget.delete("1.0", "end")
                self.text_widget.insert("1.0", f"Invalid JSON: {error}")
        except Exception as e:
            self.text_widget.delete("1.0", "end")
            self.text_widget.insert("1.0", f"Error: {str(e)}")
            
    def copy_json(self):
        text = self.text_widget.get("1.0", "end-1c")
        self.clipboard_clear()
        self.clipboard_append(text)
        
    def validate_json(self):
        current_text = self.text_widget.get("1.0", "end-1c")
        is_valid, error, _ = self.json_handler.validate_json(current_text)
        
        if is_valid:
            self.text_widget.configure(border_color="#00ff00")  # Green border for valid
        else:
            self.text_widget.configure(border_color="#ff0000")  # Red border for invalid
            # Reset border color after 2 seconds
            self.after(2000, lambda: self.text_widget.configure(border_color=("gray", "gray")))