import os
import base64
import time
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import zipfile
import shutil
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

class ModernAESGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Advanced AES Encryption Suite")
        self.root.geometry("1200x800")
        self.root.configure(bg='#0f0f23')
        
        # Modern styling
        self.setup_styles()
        
        # Encryption data
        self.current_key = None
        self.current_nonce = None
        self.current_mode = 32  # AES-256
        
        # Create main interface
        self.create_modern_interface()
        
    def setup_styles(self):
        """Setup modern, web-like styling"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure modern styles
        style.configure('Card.TFrame', background='#1e1e3f', relief='flat')
        style.configure('Header.TLabel', font=('Segoe UI', 24, 'bold'),
                       background='#0f0f23', foreground='#00ff88')
        style.configure('SubHeader.TLabel', font=('Segoe UI', 14, 'bold'),
                       background='#1e1e3f', foreground='#ffffff')
        style.configure('Body.TLabel', font=('Segoe UI', 10),
                       background='#1e1e3f', foreground='#b8b8d4')
        
        # Button styles
        style.configure('Primary.TButton', font=('Segoe UI', 10, 'bold'),
                       padding=(20, 12), focuscolor='none')
        style.map('Primary.TButton',
                 background=[('active', '#00ff88'), ('pressed', '#00cc6a'),
                           ('!active', '#2d2d5a')],
                 foreground=[('active', '#000000'), ('!active', '#ffffff')])
        
        style.configure('Secondary.TButton', font=('Segoe UI', 10),
                       padding=(15, 8), focuscolor='none')
        style.map('Secondary.TButton',
                 background=[('active', '#4a4a7a'), ('pressed', '#3a3a6a'),
                           ('!active', '#363654')],
                 foreground=[('active', '#ffffff'), ('!active', '#b8b8d4')])
        
        style.configure('Success.TButton', font=('Segoe UI', 10, 'bold'),
                       padding=(15, 8), focuscolor='none')
        style.map('Success.TButton',
                 background=[('active', '#28a745'), ('pressed', '#218838'),
                           ('!active', '#1e7e34')])
        
        style.configure('Danger.TButton', font=('Segoe UI', 10, 'bold'),
                       padding=(15, 8), focuscolor='none')
        style.map('Danger.TButton',
                 background=[('active', '#dc3545'), ('pressed', '#c82333'),
                           ('!active', '#bd2130')])

    def create_modern_interface(self):
        # Main container
        main_container = tk.Frame(self.root, bg='#0f0f23')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Header
        self.create_header(main_container)
        
        # Content area with tabs
        self.create_tabbed_interface(main_container)
        
        # Footer/Status
        self.create_footer(main_container)
    
    def create_header(self, parent):
        """Create modern header with gradient-like effect"""
        header_frame = tk.Frame(parent, bg='#0f0f23', height=80)
        header_frame.pack(fill='x', pady=(0, 20))
        header_frame.pack_propagate(False)
        
        # Main title
        title_frame = tk.Frame(header_frame, bg='#0f0f23')
        title_frame.pack(expand=True, fill='both')
        
        ttk.Label(title_frame, text="🔐 AES ENCRYPTION SUITE", 
                 style='Header.TLabel').pack(pady=(10, 0))
        
        subtitle = tk.Label(title_frame, text="Advanced File & Text Encryption with AES-GCM",
                           font=('Segoe UI', 12), bg='#0f0f23', fg='#7a7ab8')
        subtitle.pack()
        
        # Mode selector
        mode_frame = tk.Frame(header_frame, bg='#0f0f23')
        mode_frame.pack(pady=5)
        
        tk.Label(mode_frame, text="Encryption Mode:", font=('Segoe UI', 10, 'bold'),
                bg='#0f0f23', fg='#ffffff').pack(side='left', padx=(0, 10))
        
        self.mode_var = tk.StringVar(value="256")
        mode_combo = ttk.Combobox(mode_frame, textvariable=self.mode_var,
                                 values=["128", "192", "256"], state="readonly", 
                                 width=8, font=('Segoe UI', 10))
        mode_combo.pack(side='left')
    
    def create_tabbed_interface(self, parent):
        """Create modern tabbed interface"""
        # Custom notebook styling
        style = ttk.Style()
        style.configure('Custom.TNotebook', background='#0f0f23', borderwidth=0)
        style.configure('Custom.TNotebook.Tab', padding=(20, 12), font=('Segoe UI', 11, 'bold'))
        style.map('Custom.TNotebook.Tab',
                 background=[('selected', '#1e1e3f'), ('!selected', '#2d2d5a')],
                 foreground=[('selected', '#00ff88'), ('!selected', '#b8b8d4')])
        
        self.notebook = ttk.Notebook(parent, style='Custom.TNotebook')
        self.notebook.pack(fill='both', expand=True)
        
        # Text encryption tab
        self.text_frame = self.create_text_tab()
        self.notebook.add(self.text_frame, text='📝 Text Encryption')
        
        # File encryption tab
        self.file_frame = self.create_file_tab()
        self.notebook.add(self.file_frame, text='📁 File Encryption')
        
        # Key management tab
        self.key_frame = self.create_key_management_tab()
        self.notebook.add(self.key_frame, text='🔑 Key Management')
    
    def create_text_tab(self):
        """Create text encryption interface"""
        frame = ttk.Frame(self.notebook, style='Card.TFrame')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Input section card
        input_card = self.create_card(frame, "📝 Text Input")
        input_card.pack(fill='x', pady=(0, 15))
        
        self.text_input = scrolledtext.ScrolledText(
            input_card, height=8, font=('Consolas', 11),
            bg='#2d2d5a', fg='#ffffff', insertbackground='#00ff88',
            selectbackground='#00ff88', selectforeground='#000000',
            relief='flat', borderwidth=5
        )
        self.text_input.pack(fill='x', padx=15, pady=10)
        
        # AAD section card
        aad_card = self.create_card(frame, "🏷️ Additional Authenticated Data")
        aad_card.pack(fill='x', pady=(0, 15))
        
        self.aad_input = tk.Entry(
            aad_card, font=('Consolas', 11), bg='#2d2d5a', fg='#ffffff',
            insertbackground='#00ff88', relief='flat', borderwidth=5
        )
        self.aad_input.pack(fill='x', padx=15, pady=10)
        
        # Action buttons
        button_frame = tk.Frame(frame, bg='#1e1e3f')
        button_frame.pack(fill='x', pady=(0, 15))
        
        ttk.Button(button_frame, text="🔒 Encrypt Text", 
                  command=self.encrypt_text, style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(button_frame, text="🔓 Decrypt Text", 
                  command=self.decrypt_text, style='Secondary.TButton').pack(side='left', padx=5)
        
        # Results card
        results_card = self.create_card(frame, "📊 Results")
        results_card.pack(fill='both', expand=True)
        
        self.text_results = scrolledtext.ScrolledText(
            results_card, font=('Consolas', 10), bg='#2d2d5a', fg='#00ff88',
            insertbackground='#00ff88', state='disabled', relief='flat', borderwidth=5
        )
        self.text_results.pack(fill='both', expand=True, padx=15, pady=10)
        
        return frame
    
    def create_file_tab(self):
        """Create file encryption interface"""
        frame = ttk.Frame(self.notebook, style='Card.TFrame')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # File selection card
        file_card = self.create_card(frame, "📁 File/Folder Selection")
        file_card.pack(fill='x', pady=(0, 15))
        
        # File path display
        path_frame = tk.Frame(file_card, bg='#1e1e3f')
        path_frame.pack(fill='x', padx=15, pady=10)
        
        self.file_path_var = tk.StringVar(value="No file selected")
        path_label = tk.Label(path_frame, textvariable=self.file_path_var,
                             bg='#2d2d5a', fg='#b8b8d4', font=('Consolas', 10),
                             relief='flat', anchor='w', padx=10, pady=8)
        path_label.pack(fill='x')
        
        # File selection buttons
        file_btn_frame = tk.Frame(file_card, bg='#1e1e3f')
        file_btn_frame.pack(fill='x', padx=15, pady=(0, 10))
        
        ttk.Button(file_btn_frame, text="📄 Select File", 
                  command=self.select_file, style='Secondary.TButton').pack(side='left', padx=5)
        ttk.Button(file_btn_frame, text="📁 Select Folder", 
                  command=self.select_folder, style='Secondary.TButton').pack(side='left', padx=5)
        ttk.Button(file_btn_frame, text="🗑️ Clear Selection", 
                  command=self.clear_file_selection, style='Danger.TButton').pack(side='left', padx=5)
        
        # File operations card
        ops_card = self.create_card(frame, "🔐 File Operations")
        ops_card.pack(fill='x', pady=(0, 15))
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            ops_card, variable=self.progress_var, maximum=100,
            style='TProgressbar', length=300
        )
        self.progress_bar.pack(pady=10)
        
        # Operation buttons
        ops_btn_frame = tk.Frame(ops_card, bg='#1e1e3f')
        ops_btn_frame.pack(pady=10)
        
        ttk.Button(ops_btn_frame, text="🔒 Encrypt File/Folder", 
                  command=self.encrypt_file, style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(ops_btn_frame, text="🔓 Decrypt File", 
                  command=self.decrypt_file, style='Success.TButton').pack(side='left', padx=5)
        
        # File results
        file_results_card = self.create_card(frame, "📋 File Operation Results")
        file_results_card.pack(fill='both', expand=True)
        
        self.file_results = scrolledtext.ScrolledText(
            file_results_card, font=('Consolas', 10), bg='#2d2d5a', fg='#00ff88',
            insertbackground='#00ff88', state='disabled', relief='flat', borderwidth=5
        )
        self.file_results.pack(fill='both', expand=True, padx=15, pady=10)
        
        return frame
    
    def create_key_management_tab(self):
        """Create key management interface"""
        frame = ttk.Frame(self.notebook, style='Card.TFrame')
        frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Key info card
        key_info_card = self.create_card(frame, "🔑 Current Key Information")
        key_info_card.pack(fill='x', pady=(0, 15))
        
        self.key_info_text = scrolledtext.ScrolledText(
            key_info_card, height=6, font=('Consolas', 10), bg='#2d2d5a', fg='#b8b8d4',
            insertbackground='#00ff88', state='disabled', relief='flat', borderwidth=5
        )
        self.key_info_text.pack(fill='x', padx=15, pady=10)
        
        # Key operations card
        key_ops_card = self.create_card(frame, "🛠️ Key Operations")
        key_ops_card.pack(fill='x', pady=(0, 15))
        
        key_btn_frame = tk.Frame(key_ops_card, bg='#1e1e3f')
        key_btn_frame.pack(pady=15)
        
        ttk.Button(key_btn_frame, text="🎲 Generate New Key", 
                  command=self.generate_new_key, style='Primary.TButton').pack(side='left', padx=5)
        ttk.Button(key_btn_frame, text="💾 Save Key/Nonce", 
                  command=self.save_key_nonce, style='Secondary.TButton').pack(side='left', padx=5)
        ttk.Button(key_btn_frame, text="📂 Load Key/Nonce", 
                  command=self.load_key_nonce, style='Secondary.TButton').pack(side='left', padx=5)
        
        # Key export card
        export_card = self.create_card(frame, "📤 Export Options")
        export_card.pack(fill='both', expand=True)
        
        export_frame = tk.Frame(export_card, bg='#1e1e3f')
        export_frame.pack(fill='both', expand=True, padx=15, pady=15)
        
        self.key_export_text = scrolledtext.ScrolledText(
            export_frame, font=('Consolas', 9), bg='#2d2d5a', fg='#00ff88',
            insertbackground='#00ff88', state='disabled', relief='flat', borderwidth=5
        )
        self.key_export_text.pack(fill='both', expand=True)
        
        return frame
    
    def create_card(self, parent, title):
        """Create a modern card-like container"""
        card_frame = tk.Frame(parent, bg='#1e1e3f', relief='flat', bd=1)
        
        # Card header
        header = tk.Frame(card_frame, bg='#2d2d5a', height=40)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text=title, font=('Segoe UI', 12, 'bold'),
                              bg='#2d2d5a', fg='#ffffff')
        title_label.pack(expand=True, fill='both', padx=15, pady=10)
        
        return card_frame
    
    def create_footer(self, parent):
        """Create status footer"""
        footer_frame = tk.Frame(parent, bg='#1e1e3f', height=40)
        footer_frame.pack(fill='x', pady=(20, 0))
        footer_frame.pack_propagate(False)
        
        # Status
        self.status_var = tk.StringVar(value="🟢 Ready")
        status_label = tk.Label(footer_frame, textvariable=self.status_var,
                               font=('Segoe UI', 10), bg='#1e1e3f', fg='#b8b8d4')
        status_label.pack(side='left', padx=20, pady=10)
        
        # Clear all button
        ttk.Button(footer_frame, text="🗑️ Clear All", 
                  command=self.clear_all, style='Danger.TButton').pack(side='right', padx=20, pady=5)
    
    # Encryption/Decryption methods
    def aes_encrypt(self, key, plaintext, aad):
        nonce = os.urandom(12)
        aesgcm = AESGCM(key)
        ciphertext = aesgcm.encrypt(nonce, plaintext, aad)
        return nonce, ciphertext
    
    def aes_decrypt(self, key, nonce, ciphertext, aad):
        aesgcm = AESGCM(key)
        return aesgcm.decrypt(nonce, ciphertext, aad)
    
    def encrypt_text(self):
        try:
            plaintext = self.text_input.get("1.0", tk.END).strip()
            if not plaintext:
                messagebox.showwarning("Warning", "Please enter text to encrypt!")
                return
            
            aad = self.aad_input.get().encode('utf-8')
            key_size = int(self.mode_var.get()) // 8
            self.current_key = os.urandom(key_size)
            
            start_time = time.time()
            self.current_nonce, ciphertext = self.aes_encrypt(self.current_key, plaintext.encode(), aad)
            end_time = time.time()
            
            self.display_text_results("ENCRYPTION", plaintext, ciphertext, aad, start_time, end_time)
            self.update_key_info()
            self.status_var.set("🟢 Text encryption successful!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
            self.status_var.set("🔴 Encryption failed!")
    
    def decrypt_text(self):
        try:
            if not self.current_key or not self.current_nonce:
                messagebox.showwarning("Warning", "No key/nonce available! Please encrypt text first or load a key.")
                return
                
            input_text = self.text_input.get("1.0", tk.END).strip()
            if not input_text:
                messagebox.showwarning("Warning", "Please enter Base64 ciphertext to decrypt!")
                return
            
            aad = self.aad_input.get().encode('utf-8')
            ciphertext = base64.b64decode(input_text)
            
            start_time = time.time()
            plaintext = self.aes_decrypt(self.current_key, self.current_nonce, ciphertext, aad).decode()
            end_time = time.time()
            
            self.display_text_results("DECRYPTION", plaintext, ciphertext, aad, start_time, end_time)
            self.status_var.set("🟢 Text decryption successful!")
            
        except InvalidTag:
            messagebox.showerror("Error", "Authentication failed! Wrong key or tampered data.")
            self.status_var.set("🔴 Authentication failed!")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
            self.status_var.set("🔴 Decryption failed!")
    
    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="Select file to encrypt/decrypt",
            filetypes=[("All Files", "*.*")]
        )
        if file_path:
            self.selected_path = file_path
            self.file_path_var.set(f"📄 {os.path.basename(file_path)}")
            self.status_var.set(f"🟡 File selected: {os.path.basename(file_path)}")
    
    def select_folder(self):
        folder_path = filedialog.askdirectory(title="Select folder to encrypt")
        if folder_path:
            self.selected_path = folder_path
            self.file_path_var.set(f"📁 {os.path.basename(folder_path)}")
            self.status_var.set(f"🟡 Folder selected: {os.path.basename(folder_path)}")
    
    def clear_file_selection(self):
        self.selected_path = None
        self.file_path_var.set("No file selected")
        self.status_var.set("🟢 File selection cleared")
    
    def encrypt_file(self):
        try:
            if not hasattr(self, 'selected_path') or not self.selected_path:
                messagebox.showwarning("Warning", "Please select a file or folder first!")
                return
            
            # Generate new key for file encryption
            key_size = int(self.mode_var.get()) // 8
            self.current_key = os.urandom(key_size)
            
            path = Path(self.selected_path)
            start_time = time.time()
            
            if path.is_file():
                self.encrypt_single_file(path)
            elif path.is_dir():
                self.encrypt_folder(path)
            
            end_time = time.time()
            self.display_file_results("ENCRYPTION", path, start_time, end_time)
            self.update_key_info()
            self.status_var.set("🟢 File encryption completed!")
            
        except Exception as e:
            messagebox.showerror("Error", f"File encryption failed: {str(e)}")
            self.status_var.set("🔴 File encryption failed!")
    
    def encrypt_single_file(self, file_path):
        """Encrypt a single file"""
        with open(file_path, 'rb') as f:
            file_data = f.read()
        
        aad = f"file:{file_path.name}".encode('utf-8')
        self.current_nonce, ciphertext = self.aes_encrypt(self.current_key, file_data, aad)
        
        # Save encrypted file
        encrypted_path = file_path.with_suffix(file_path.suffix + '.aes')
        with open(encrypted_path, 'wb') as f:
            f.write(self.current_nonce + ciphertext)
        
        return encrypted_path
    
    def encrypt_folder(self, folder_path):
        """Encrypt entire folder by zipping and then encrypting"""
        # Create zip file
        zip_path = folder_path.with_suffix('.zip')
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for file_path in folder_path.rglob('*'):
                if file_path.is_file():
                    zipf.write(file_path, file_path.relative_to(folder_path))
        
        # Encrypt zip file
        with open(zip_path, 'rb') as f:
            zip_data = f.read()
        
        aad = f"folder:{folder_path.name}".encode('utf-8')
        self.current_nonce, ciphertext = self.aes_encrypt(self.current_key, zip_data, aad)
        
        # Save encrypted folder
        encrypted_path = folder_path.with_suffix('.folder.aes')
        with open(encrypted_path, 'wb') as f:
            f.write(self.current_nonce + ciphertext)
        
        # Clean up zip file
        os.remove(zip_path)
        return encrypted_path
    
    def decrypt_file(self):
        try:
            if not hasattr(self, 'selected_path') or not self.selected_path:
                messagebox.showwarning("Warning", "Please select an encrypted file (.aes) first!")
                return
            
            if not self.current_key:
                messagebox.showwarning("Warning", "No decryption key available! Please load a key first.")
                return
            
            file_path = Path(self.selected_path)
            if not file_path.suffix == '.aes':
                messagebox.showwarning("Warning", "Please select an encrypted file (.aes)!")
                return
            
            start_time = time.time()
            
            # Read encrypted file
            with open(file_path, 'rb') as f:
                encrypted_data = f.read()
            
            # Extract nonce and ciphertext
            nonce = encrypted_data[:12]
            ciphertext = encrypted_data[12:]
            
            # Determine AAD based on file type
            if '.folder.aes' in file_path.name:
                original_name = file_path.name.replace('.folder.aes', '')
                aad = f"folder:{original_name}".encode('utf-8')
                is_folder = True
            else:
                original_name = file_path.name.replace('.aes', '')
                aad = f"file:{original_name}".encode('utf-8')
                is_folder = False
            
            # Decrypt
            decrypted_data = self.aes_decrypt(self.current_key, nonce, ciphertext, aad)
            
            if is_folder:
                # Handle folder decryption
                zip_path = file_path.parent / f"{original_name}.zip"
                with open(zip_path, 'wb') as f:
                    f.write(decrypted_data)
                
                # Extract zip
                extract_path = file_path.parent / original_name
                with zipfile.ZipFile(zip_path, 'r') as zipf:
                    zipf.extractall(extract_path)
                
                os.remove(zip_path)
                output_path = extract_path
            else:
                # Handle file decryption
                output_path = file_path.parent / original_name
                with open(output_path, 'wb') as f:
                    f.write(decrypted_data)
            
            end_time = time.time()
            self.display_file_results("DECRYPTION", output_path, start_time, end_time)
            self.status_var.set("🟢 File decryption completed!")
            
        except InvalidTag:
            messagebox.showerror("Error", "Authentication failed! Wrong key or tampered file.")
            self.status_var.set("🔴 Authentication failed!")
        except Exception as e:
            messagebox.showerror("Error", f"File decryption failed: {str(e)}")
            self.status_var.set("🔴 File decryption failed!")
    
    def generate_new_key(self):
        key_size = int(self.mode_var.get()) // 8
        self.current_key = os.urandom(key_size)
        self.current_nonce = None  # Will be generated during encryption
        self.update_key_info()
        self.status_var.set("🟢 New key generated!")
    
    def save_key_nonce(self):
        if not self.current_key:
            messagebox.showwarning("Warning", "No key to save!")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".key",
            filetypes=[("Key Files", "*.key"), ("All Files", "*.*")]
        )
        if file_path:
            with open(file_path, "w") as f:
                f.write(f"# AES-{len(self.current_key)*8} Key File\n")
                f.write(f"KEY={base64.b64encode(self.current_key).decode()}\n")
                if self.current_nonce:
                    f.write(f"NONCE={base64.b64encode(self.current_nonce).decode()}\n")
            messagebox.showinfo("Saved", f"Key saved to {file_path}")
            self.status_var.set("🟢 Key/nonce saved!")
    
    def load_key_nonce(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Key Files", "*.key"), ("All Files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, "r") as f:
                    lines = f.readlines()
                
                for line in lines:
                    line = line.strip()
                    if line.startswith("KEY="):
                        key_b64 = line.split("=", 1)[1]
                        self.current_key = base64.b64decode(key_b64)
                    elif line.startswith("NONCE="):
                        nonce_b64 = line.split("=", 1)[1]
                        self.current_nonce = base64.b64decode(nonce_b64)
                
                self.update_key_info()
                messagebox.showinfo("Loaded", "Key loaded successfully!")
                self.status_var.set("🟢 Key/nonce loaded!")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load key: {str(e)}")
    
    def update_key_info(self):
        """Update key information display"""
        self.key_info_text.config(state='normal')
        self.key_info_text.delete("1.0", tk.END)
        
        if self.current_key:
            key_info = f"""🔑 Key Information:
• Algorithm: AES-{len(self.current_key)*8}-GCM
• Key Size: {len(self.current_key)*8} bits ({len(self.current_key)} bytes)
• Key (Base64): {base64.b64encode(self.current_key).decode()}
• Nonce Available: {'Yes' if self.current_nonce else 'No (will be generated)'}
"""
            if self.current_nonce:
                key_info += f"• Nonce (Base64): {base64.b64encode(self.current_nonce).decode()}\n"
        else:
            key_info = "🔑 No encryption key available\n• Generate a new key or load an existing one"
        
        self.key_info_text.insert("1.0", key_info)
        self.key_info_text.config(state='disabled')
        
        # Update key export
        self.key_export_text.config(state='normal')
        self.key_export_text.delete("1.0", tk.END)
        
        if self.current_key:
            export_text = f"""📤 Export Data:

KEY={base64.b64encode(self.current_key).decode()}"""
            if self.current_nonce:
                export_text += f"\nNONCE={base64.b64encode(self.current_nonce).decode()}"
            
            export_text += f"""

🔗 JSON Format:
{{
    "algorithm": "AES-{len(self.current_key)*8}-GCM",
    "key": "{base64.b64encode(self.current_key).decode()}",
    "nonce": "{base64.b64encode(self.current_nonce).decode() if self.current_nonce else 'null'}"
}}"""
        else:
            export_text = "📤 No key data to export"
        
        self.key_export_text.insert("1.0", export_text)
        self.key_export_text.config(state='disabled')
    
    def display_text_results(self, mode, text, ciphertext, aad, start_time, end_time):
        """Display text encryption/decryption results"""
        self.text_results.config(state='normal')
        self.text_results.delete("1.0", tk.END)
        
        results = f"""🔒 {mode} RESULTS
{'='*80}

📝 Text ({mode.lower()}ed):
{text[:500]}{'...' if len(text) > 500 else ''}

🔑 Key (Base64):
{base64.b64encode(self.current_key).decode() if self.current_key else 'N/A'}

🎲 Nonce (Base64):
{base64.b64encode(self.current_nonce).decode() if self.current_nonce else 'N/A'}

🏷️ AAD:
{aad.decode() if aad else '(None)'}

🔐 Ciphertext (Base64):
{base64.b64encode(ciphertext).decode()}

📊 Statistics:
• Text Size: {len(text.encode())} bytes
• Ciphertext Size: {len(ciphertext)} bytes
• Key Size: {len(self.current_key)*8 if self.current_key else 0} bits
• Nonce Size: {len(self.current_nonce)*8 if self.current_nonce else 0} bits
• Processing Time: {(end_time - start_time)*1000:.3f} ms
• Algorithm: AES-{len(self.current_key)*8 if self.current_key else 'N/A'}-GCM

💡 Tip: Copy the ciphertext above to decrypt it later!
"""
        self.text_results.insert("1.0", results)
        self.text_results.config(state='disabled')
    
    def display_file_results(self, mode, file_path, start_time, end_time):
        """Display file encryption/decryption results"""
        self.file_results.config(state='normal')
        self.file_results.delete("1.0", tk.END)
        
        if isinstance(file_path, Path):
            file_stats = file_path.stat() if file_path.exists() else None
            file_size = file_stats.st_size if file_stats else 0
        else:
            file_size = 0
        
        results = f"""📁 FILE {mode} RESULTS
{'='*80}

📂 File/Folder: {file_path.name if isinstance(file_path, Path) else file_path}
📍 Location: {file_path.parent if isinstance(file_path, Path) else 'N/A'}

🔑 Encryption Details:
• Algorithm: AES-{len(self.current_key)*8 if self.current_key else 'N/A'}-GCM
• Key Size: {len(self.current_key)*8 if self.current_key else 0} bits
• Authentication: GCM Mode (Built-in)

📊 File Statistics:
• File Size: {file_size:,} bytes ({file_size/1024:.2f} KB)
• Processing Time: {(end_time - start_time)*1000:.3f} ms
• Status: {mode} completed successfully ✅

💾 Output: {'Encrypted file saved with .aes extension' if mode == 'ENCRYPTION' else 'Original file/folder restored'}

🔒 Security: File integrity protected by AES-GCM authentication
"""
        self.file_results.insert("1.0", results)
        self.file_results.config(state='disabled')
    
    def clear_all(self):
        """Clear all data and reset the interface"""
        # Clear text inputs
        self.text_input.delete("1.0", tk.END)
        self.aad_input.delete(0, tk.END)
        
        # Clear file selection
        if hasattr(self, 'selected_path'):
            self.selected_path = None
        self.file_path_var.set("No file selected")
        
        # Clear results
        self.text_results.config(state='normal')
        self.text_results.delete("1.0", tk.END)
        self.text_results.config(state='disabled')
        
        self.file_results.config(state='normal')
        self.file_results.delete("1.0", tk.END)
        self.file_results.config(state='disabled')
        
        # Reset encryption data
        self.current_key = None
        self.current_nonce = None
        
        # Update key info
        self.update_key_info()
        
        # Reset progress
        self.progress_var.set(0)
        
        # Update status
        self.status_var.set("🗑️ All data cleared - Ready for new operations")

def main():
    root = tk.Tk()
    app = ModernAESGUI(root)
    
    # Center window on screen
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()