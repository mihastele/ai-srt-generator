import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext
import threading
import os
from pathlib import Path
from srt_maker import SRTMaker

class SRTMakerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SRT AI Maker - Whisper Subtitle Generator")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Initialize SRT maker
        self.srt_maker = None
        self.processing = False
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="SRT AI Maker", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # File selection
        ttk.Label(main_frame, text="Input File:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.file_path_var = tk.StringVar()
        self.file_entry = ttk.Entry(main_frame, textvariable=self.file_path_var, width=50)
        self.file_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 5))
        
        self.browse_button = ttk.Button(main_frame, text="Browse", command=self.browse_file)
        self.browse_button.grid(row=1, column=2, pady=5)
        
        # Language selection
        ttk.Label(main_frame, text="Language:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.language_var = tk.StringVar(value="en")
        language_frame = ttk.Frame(main_frame)
        language_frame.grid(row=2, column=1, sticky=tk.W, pady=5)
        
        ttk.Radiobutton(language_frame, text="English", variable=self.language_var, value="en").pack(side=tk.LEFT)
        ttk.Radiobutton(language_frame, text="Slovene", variable=self.language_var, value="sl").pack(side=tk.LEFT, padx=(20, 0))
        
        # Model selection
        ttk.Label(main_frame, text="Model Quality:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.model_var = tk.StringVar(value="large-v3")
        model_combo = ttk.Combobox(main_frame, textvariable=self.model_var, values=[
            "tiny", "base", "small", "medium", "large", "large-v2", "large-v3"
        ], state="readonly", width=15)
        model_combo.grid(row=3, column=1, sticky=tk.W, pady=5)
        
        # Model info
        model_info = ttk.Label(main_frame, text="(large-v3 = highest precision, tiny = fastest)", 
                              font=("Arial", 8), foreground="gray")
        model_info.grid(row=3, column=1, sticky=tk.W, pady=(25, 5))
        
        # Output directory
        ttk.Label(main_frame, text="Output Directory:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.output_dir_var = tk.StringVar()
        self.output_entry = ttk.Entry(main_frame, textvariable=self.output_dir_var, width=50)
        self.output_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5, padx=(5, 5))
        
        self.output_browse_button = ttk.Button(main_frame, text="Browse", command=self.browse_output_dir)
        self.output_browse_button.grid(row=4, column=2, pady=5)
        
        # Process button
        self.process_button = ttk.Button(main_frame, text="Generate SRT Subtitles", 
                                       command=self.start_processing, style="Accent.TButton")
        self.process_button.grid(row=5, column=0, columnspan=3, pady=20)
        
        # Progress bar
        self.progress_var = tk.StringVar(value="Ready")
        self.progress_label = ttk.Label(main_frame, textvariable=self.progress_var)
        self.progress_label.grid(row=6, column=0, columnspan=3, pady=5)
        
        self.progress_bar = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress_bar.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Log output
        ttk.Label(main_frame, text="Output Log:").grid(row=8, column=0, sticky=tk.W, pady=(20, 5))
        self.log_text = scrolledtext.ScrolledText(main_frame, height=12, width=80)
        self.log_text.grid(row=9, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Configure row weight for text area
        main_frame.rowconfigure(9, weight=1)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready to process files")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=10, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def browse_file(self):
        """Browse for input file."""
        file_types = [
            ("All Supported", "*.mp4;*.avi;*.mov;*.mkv;*.wmv;*.flv;*.webm;*.mp3;*.wav;*.flac;*.aac;*.ogg;*.m4a;*.wma"),
            ("Video files", "*.mp4;*.avi;*.mov;*.mkv;*.wmv;*.flv;*.webm"),
            ("Audio files", "*.mp3;*.wav;*.flac;*.aac;*.ogg;*.m4a;*.wma"),
            ("All files", "*.*")
        ]
        
        filename = filedialog.askopenfilename(
            title="Select video or audio file",
            filetypes=file_types
        )
        
        if filename:
            self.file_path_var.set(filename)
            # Auto-set output directory to same as input file
            if not self.output_dir_var.get():
                self.output_dir_var.set(str(Path(filename).parent))
    
    def browse_output_dir(self):
        """Browse for output directory."""
        directory = filedialog.askdirectory(title="Select output directory")
        if directory:
            self.output_dir_var.set(directory)
    
    def log_message(self, message):
        """Add message to log output."""
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def start_processing(self):
        """Start the processing in a separate thread."""
        if self.processing:
            return
        
        # Validate inputs
        input_file = self.file_path_var.get().strip()
        if not input_file:
            messagebox.showerror("Error", "Please select an input file")
            return
        
        if not os.path.exists(input_file):
            messagebox.showerror("Error", "Input file does not exist")
            return
        
        output_dir = self.output_dir_var.get().strip()
        if not output_dir:
            output_dir = str(Path(input_file).parent)
            self.output_dir_var.set(output_dir)
        
        # Start processing thread
        self.processing = True
        self.process_button.config(state="disabled")
        self.progress_bar.start()
        self.progress_var.set("Processing...")
        self.log_text.delete(1.0, tk.END)
        
        # Run in separate thread to prevent UI freezing
        thread = threading.Thread(target=self.process_file)
        thread.daemon = True
        thread.start()
    
    def process_file(self):
        """Process the file (runs in separate thread)."""
        try:
            input_file = self.file_path_var.get().strip()
            language = self.language_var.get()
            model_size = self.model_var.get()
            output_dir = self.output_dir_var.get().strip()
            
            # Create output filename
            input_path = Path(input_file)
            output_file = Path(output_dir) / f"{input_path.stem}_{language}.srt"
            
            self.log_message(f"Starting processing...")
            self.log_message(f"Input file: {input_file}")
            self.log_message(f"Language: {language}")
            self.log_message(f"Model: {model_size}")
            self.log_message(f"Output file: {output_file}")
            self.log_message("")
            
            # Create SRT maker instance
            self.srt_maker = SRTMaker(model_size=model_size)
            
            # Process the file
            result = self.srt_maker.process_file(input_file, language, str(output_file))
            
            self.log_message("")
            self.log_message(f"SUCCESS! SRT file created: {result}")
            self.log_message(f"Processing completed successfully!")
            
            # Show success message
            self.root.after(0, lambda: messagebox.showinfo("Success", 
                f"SRT file created successfully!\n\nOutput: {result}"))
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.log_message("")
            self.log_message(error_msg)
            
            # Show error message
            self.root.after(0, lambda: messagebox.showerror("Error", error_msg))
        
        finally:
            # Reset UI state
            self.root.after(0, self.processing_finished)
    
    def processing_finished(self):
        """Reset UI after processing is finished."""
        self.processing = False
        self.process_button.config(state="normal")
        self.progress_bar.stop()
        self.progress_var.set("Ready")
        self.status_var.set("Processing completed")

def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = SRTMakerGUI(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        root.quit()

if __name__ == "__main__":
    main()
