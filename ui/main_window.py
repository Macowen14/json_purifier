import customtkinter as ctk
from tkinter import filedialog, messagebox
import json
import os
from ui.widgets import JSONTreeView, JSONTableView, JSONTextView
from utils.json_handler import JSONHandler
from utils.table_formatter import TableFormatter

class JSONViewerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("JSON Viewer Pro")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        self.json_handler = JSONHandler()
        self.table_formatter = TableFormatter()
        self.current_file_path = None
        self.json_data = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Configure grid layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Create sidebar
        self.create_sidebar()
        
        # Create main content area
        self.create_main_content()
        
    def create_sidebar(self):
        # Sidebar frame
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, rowspan=4, sticky="nsew")
        self.sidebar.grid_rowconfigure(8, weight=1)
        
        # Logo and title
        self.logo_label = ctk.CTkLabel(
            self.sidebar, 
            text="JSON Viewer Pro", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=20)
        
        # Load JSON button
        self.load_btn = ctk.CTkButton(
            self.sidebar,
            text="Load JSON File",
            command=self.load_json_file
        )
        self.load_btn.grid(row=1, column=0, padx=20, pady=10)
        
        # Save JSON button
        self.save_btn = ctk.CTkButton(
            self.sidebar,
            text="Save JSON File",
            command=self.save_json_file
        )
        self.save_btn.grid(row=2, column=0, padx=20, pady=10)
        
        # Stats button
        self.stats_btn = ctk.CTkButton(
            self.sidebar,
            text="Show Stats",
            command=self.show_stats
        )
        self.stats_btn.grid(row=3, column=0, padx=20, pady=10)
        
        # View mode selector
        self.view_label = ctk.CTkLabel(self.sidebar, text="View Mode:")
        self.view_label.grid(row=4, column=0, padx=20, pady=(20, 0))
        
        self.view_option = ctk.CTkOptionMenu(
            self.sidebar,
            values=["Tree View", "Table View", "Text View"],
            command=self.change_view_mode
        )
        self.view_option.set("Tree View")
        self.view_option.grid(row=5, column=0, padx=20, pady=10)
        
        # Theme selector
        self.appearance_label = ctk.CTkLabel(self.sidebar, text="Appearance Mode:")
        self.appearance_label.grid(row=7, column=0, padx=20, pady=(20, 0))
        
        self.appearance_option = ctk.CTkOptionMenu(
            self.sidebar,
            values=["Light", "Dark", "System"],
            command=self.change_appearance_mode
        )
        self.appearance_option.set("System")
        self.appearance_option.grid(row=8, column=0, padx=20, pady=(10, 20))
        
    def create_main_content(self):
        # Main content frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=1, rowspan=4, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(1, weight=1)
        
        # File info label
        self.file_info_label = ctk.CTkLabel(
            self.main_frame, 
            text="No file loaded",
            font=ctk.CTkFont(size=14),
            anchor="w"
        )
        self.file_info_label.grid(row=0, column=0, padx=20, pady=10, sticky="ew")
        
        # Create tab view for different displays
        self.create_display_area()
        
    def create_display_area(self):
        # Create tab view
        self.tab_view = ctk.CTkTabview(self.main_frame)
        self.tab_view.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        
        # Create tabs
        self.tree_tab = self.tab_view.add("Tree View")
        self.table_tab = self.tab_view.add("Table View") 
        self.text_tab = self.tab_view.add("Text View")
        
        # Configure tabs to expand
        for tab in [self.tree_tab, self.table_tab, self.text_tab]:
            tab.grid_columnconfigure(0, weight=1)
            tab.grid_rowconfigure(0, weight=1)
        
        # Initialize widgets for each tab
        self.tree_view = JSONTreeView(self.tree_tab, self.json_handler)
        self.tree_view.grid(row=0, column=0, sticky="nsew")
        
        self.table_view = JSONTableView(self.table_tab, self.json_handler, self.table_formatter)
        self.table_view.grid(row=0, column=0, sticky="nsew")
        
        self.text_view = JSONTextView(self.text_tab, self.json_handler)
        self.text_view.grid(row=0, column=0, sticky="nsew")
        
    def load_json_file(self):
        file_path = filedialog.askopenfilename(
            title="Select JSON File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                data, error = self.json_handler.load_json(file_path)
                if error:
                    messagebox.showerror("Error", error)
                    return
                    
                self.json_data = data
                self.current_file_path = file_path
                
                # Update file info
                filename = os.path.basename(file_path)
                self.file_info_label.configure(text=f"Loaded: {filename}")
                
                # Update all views
                self.update_all_views()
                
                messagebox.showinfo("Success", "JSON file loaded successfully!")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
    
    def save_json_file(self):
        if not self.json_data:
            messagebox.showwarning("Warning", "No JSON data to save!")
            return
            
        file_path = filedialog.asksaveasfilename(
            title="Save JSON File",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                success, error = self.json_handler.save_json(self.json_data, file_path)
                if success:
                    self.current_file_path = file_path
                    filename = os.path.basename(file_path)
                    self.file_info_label.configure(text=f"Saved: {filename}")
                    messagebox.showinfo("Success", "JSON file saved successfully!")
                else:
                    messagebox.showerror("Error", error)
                    
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def show_stats(self):
        if not self.json_data:
            messagebox.showwarning("Warning", "No JSON data loaded!")
            return
            
        stats = self.json_handler.get_json_stats(self.json_data)
        
        stats_text = "JSON Statistics:\n\n"
        for key, value in stats.items():
            stats_text += f"{key}: {value}\n"
            
        messagebox.showinfo("JSON Statistics", stats_text)
    
    def update_all_views(self):
        if self.json_data is not None:
            self.tree_view.display_json(self.json_data)
            self.table_view.display_json(self.json_data)
            self.text_view.display_json(self.json_data)
    
    def change_view_mode(self, choice):
        # Activate the selected tab
        if choice == "Tree View":
            self.tab_view.set("Tree View")
        elif choice == "Table View":
            self.tab_view.set("Table View")
        elif choice == "Text View":
            self.tab_view.set("Text View")
    
    def change_appearance_mode(self, new_appearance_mode):
        ctk.set_appearance_mode(new_appearance_mode)