import customtkinter as ctk
from ui.main_window import JSONViewerApp

def main():
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")
    
    app = JSONViewerApp()
    app.mainloop()

if __name__ == "__main__":
    main()