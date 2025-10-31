JSON Viewer Pro - Installation and Usage Guide

DESCRIPTION:
A professional JSON file viewer with multiple visualization modes including Tree View, 
Table View, and Text View. Supports loading, editing, prettifying, and saving JSON files.

PREREQUISITES FOR LINUX (Ubuntu/Debian):
sudo apt update
sudo apt install python3-tk

FEATURES:
- Load and view JSON files of any complexity
- Three viewing modes: Tree, Table, and Text
- Prettify JSON formatting
- Copy JSON to clipboard
- Save modified JSON files
- Modern, customizable UI with light/dark themes
- Error handling with user-friendly messages

INSTALLATION:

1. Prerequisites:
   - Python 3.8 or higher
   - pip (Python package manager)
   - tkinter (usually included with Python, on Linux: sudo apt install python3-tk)

2. Installation Steps:

   a) Create a virtual environment (recommended):
      python -m venv json_viewer_env
      source json_viewer_env/bin/activate  # On Windows: json_viewer_env\Scripts\activate

   b) Install required packages:
      pip install -r requirements.txt

   c) Run the application:
      python main.py

3. Required Packages:
   - customtkinter: Modern UI components
   - Pillow: Image support
   - pandas: Data manipulation for table view

TROUBLESHOOTING:

Common Issues:
1. "No module named 'tkinter'":
   - On Ubuntu/Debian: sudo apt install python3-tk
   - On Fedora: sudo dnf install python3-tkinter
   - On Arch: sudo pacman -S tk

2. If you get import errors, ensure all packages are installed correctly
3. For large JSON files, the application might take a moment to render
4. If table view doesn't display properly, try tree view for complex nested structures
5. Ensure JSON files are properly formatted UTF-8 encoded

USAGE:

1. Loading JSON Files:
   - Click "Load JSON File" button
   - Select your JSON file
   - The file will be loaded and displayed in all three views

2. Viewing Modes:
   - Tree View: Hierarchical view of JSON structure
   - Table View: Tabular representation (best for arrays of objects)
   - Text View: Raw JSON with prettify and copy options

3. Saving Files:
   - Click "Save JSON File" to save current JSON data
   - Choose location and filename

4. Customization:
   - Change appearance mode (Light/Dark/System) in sidebar
   - Switch between view modes using the dropdown