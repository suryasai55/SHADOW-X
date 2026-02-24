import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import json
import os
import smtplib
import ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.audio import MIMEAudio
from PIL import Image, ImageTk
import numpy as np
import webbrowser
import threading # Important for keeping the GUI responsive
import wave
import struct
import math
import cv2
import tempfile

# --- Configuration ---
USER_DATA_FILE = "user_data.json"
PROJECT_INFO_FILE = "project_info.html"

# Ensure project_info.html exists for testing purposes
if not os.path.exists(PROJECT_INFO_FILE):
    with open(PROJECT_INFO_FILE, "w") as f:
        f.write("""
        <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Project Information</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 40px;
            background-color: #f8f8f8;
            color: #333;
            position: relative;
        }

        .watermark-container {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            pointer-events: none;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .watermark-container img {
            max-width: 60%;
            opacity: 0.12;
        }

        h1, h2 {
            color: #333366;
            border-bottom: 2px solid #333366;
            padding-bottom: 5px;
        }

        table {
            border-collapse: collapse;
            width: 80%;
            margin-bottom: 30px;
        }

        th, td {
            text-align: left;
            padding: 10px 15px;
            border: 1px solid #999;
        }

        th {
            background-color: #eaeaea;
        }

        .logo {
            float: right;
            width: 120px;
        }
    </style>
</head>
<body>

    <!-- Watermark in background -->
    <div class="watermark-container">
        <img src="sup.jpg" alt="Watermark Logo">
    </div>

    <!-- Top-right company logo -->
    <img src="sup.jpg" alt="Suprja Logo" class="logo">

    <h1>Project Information</h1>
    <p>This project was developed by <strong>M.Surya Sai</strong>, <strong>B.Chakradhar</strong>, <strong>N.Tarun Teja</strong>, and <strong>K.Leela Venkat</strong> as part of a <strong>Cyber Security Internship</strong>. The project is designed to <strong>secure organizations in the real world from cyber frauds performed by hackers</strong>.</p>

    <table>
        <tr><th>Project Details</th><th>Value</th></tr>
        <tr><td>Project Name</td><td>Image Steganography - Shadow-X</td></tr>
        <tr><td>Project Description</td><td>Hiding secret messages with optional encryption inside image files using LSB Steganography.</td></tr>
        <tr><td>Project Start Date</td><td>26-JUNE-2023</td></tr>
        <tr><td>Project End Date</td><td>26-JULY-2023</td></tr>
        <tr><td>Project Status</td><td>Completed</td></tr>
    </table>

    <h2>Company Details</h2>
    <table>
        <tr><th>Company</th><th>Value</th></tr>
        <tr><td>Name</td><td>Supraja Technologies</td></tr>
        <tr><td>Email</td><td>contact@suprajatechnologies.com</td></tr>
    </table>

    <h2>Project Tech Stack</h2>
    <table>
        <tr><th>Component</th><th>Details</th></tr>
        <tr><td>Language</td><td>Python</td></tr>
        <tr><td>GUI Framework</td><td>Tkinter (Custom styled using dark theme)</td></tr>
        <tr><td>Libraries</td><td>Pillow, NumPy, smtplib, ssl, webbrowser, os</td></tr>
        <tr><td>Packages Used</td><td>
            <ul>
                <li><code>Pillow</code> – for image manipulation</li>
                <li><code>NumPy</code> – for pixel-level editing</li>
                <li><code>smtplib</code>, <code>ssl</code> – for email sending</li>
                <li><code>tkinter.scrolledtext</code>, <code>filedialog</code>, <code>messagebox</code> – for GUI interactions</li>
            </ul>
        </td></tr>
        <tr><td>Features Implemented</td><td>
            <ul>
                <li>Image Injection (Hide Message)</li>
                <li>Message Extraction (Decode)</li>
                <li>Optional Encryption using XOR and password</li>
                <li>Email dispatch of stego-image via SMTP</li>
                <li>Splash screen with animation</li>
                <li>Login authentication</li>
                <li>Dark hacker-themed interface (Gen Z inspired)</li>
            </ul>
        </td></tr>
        <tr><td>Output Format</td><td>PNG (preferred), BMP (optional)</td></tr>
    </table>

</body>
</html>
        """)


class SplashScreen(tk.Toplevel):
    """
    Displays an animated splash screen before the main application.
    """
    def __init__(self, parent, on_complete):
        super().__init__(parent)
        self.parent_root = parent
        self.on_complete = on_complete
        self.configure(bg="black")
        self.geometry("500x300+500+200")
        self.overrideredirect(True)  # Removes window decorations (title bar, close button)
        self.label = tk.Label(self, text="", font=("Consolas", 24, "bold"), bg="black", fg="orange")
        self.label.pack(expand=True)
        self.full_text = "☠SHADOW-X☠"
        self.animate(0)

    def animate(self, i):
        """Animates the text on the splash screen."""
        if i <= len(self.full_text):
            self.label.config(text=self.full_text[:i])
            self.after(100, lambda: self.animate(i + 1))
        else:
            self.setup_splash_buttons()

    def setup_splash_buttons(self):
        """Adds buttons to the splash screen after animation completes."""
        button_frame = tk.Frame(self, bg="black")
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="▶ Continue", command=self.start_next_screen,
                  bg="#00FF9F", fg="black", font=("Consolas", 12, "bold"), padx=10, pady=5).pack(side="left", padx=10)

        tk.Button(button_frame, text="❌ Exit", command=self.exit_application,
                  bg="#FF3131", fg="white", font=("Consolas", 12, "bold"), padx=10, pady=5).pack(side="left", padx=10)

    def open_project_info(self):
        """Opens the project_info.html file in the default web browser."""
        try:
            webbrowser.open(os.path.abspath(PROJECT_INFO_FILE))
        except Exception as e:
            messagebox.showerror("Error", f"Could not open project info: {e}")

    def start_next_screen(self):
        """Destroys splash screen and calls the callback to launch the next screen (LoginWindow)."""
        self.destroy()
        self.on_complete(self.parent_root)

    def exit_application(self):
        """Exits the entire application."""
        self.destroy()
        self.parent_root.destroy()
        self.parent_root.quit()


class MainSelectionScreen(tk.Toplevel):
    """
    Displays the main selection screen (Image Steg, Audio Steg, Project Info) AFTER login.
    """
    def __init__(self, parent, launch_image_steg_callback, launch_audio_steg_callback, launch_video_steg_callback, launch_project_info_callback):
        super().__init__(parent)
        self.parent_root = parent
        self.launch_image_steg_callback = launch_image_steg_callback
        self.launch_audio_steg_callback = launch_audio_steg_callback
        self.launch_video_steg_callback = launch_video_steg_callback
        self.launch_project_info_callback = launch_project_info_callback

        self.title("Shadow-X Menu")
        self.geometry("600x400")
        self.configure(bg="#0f0f0f")
        self.resizable(False, False)

        self.create_widgets()
        # Center the window
        self.update_idletasks()
        x = self.winfo_screenwidth() // 2 - self.winfo_width() // 2
        y = self.winfo_screenheight() // 2 - self.winfo_height() // 2
        self.geometry(f"+{x}+{y}")


    def create_widgets(self):
        """Creates widgets for the main selection screen."""
        tk.Label(self, text="Choose Your Module",
                 font=("Consolas", 24, "bold"), fg="#00FF9F", bg="#0f0f0f").pack(pady=40)

        button_frame = tk.Frame(self, bg="#0f0f0f")
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="📸 Image Steg",
                  command=self._launch_image_steg_app,
                  font=("Consolas", 14, "bold"), bg="#FF3131", fg="white",
                  width=15, height=2, bd=0, relief="flat", activebackground="#a00000").pack(pady=10)

        tk.Button(button_frame, text="🎧 Audio Steg",
                  command=self._launch_audio_steg_app,
                  font=("Consolas", 14, "bold"), bg="#8a2be2", fg="white",
                  width=15, height=2, bd=0, relief="flat", activebackground="#6a1be0").pack(pady=10)
        
        tk.Button(button_frame, text="🎬 Video Steg",
                  command=self._launch_video_steg_app,
                  font=("Consolas", 14, "bold"), bg="#FF3131", fg="white",
                  width=15, height=2, bd=0, relief="flat", activebackground="#a00000").pack(pady=10)

        tk.Button(self, text="ℹ️ Project Info",
                  command=self.launch_project_info_callback,
                  font=("Consolas", 10, "bold"), bg="#1a1a1a", fg="#00FF9F",
                  bd=0, relief="flat", activebackground="#333333").pack(side="bottom", pady=20)

    def _launch_image_steg_app(self):
        """Destroys selection screen and launches main ShadowXApp GUI."""
        self.destroy()
        # Deiconify the parent root which was hidden for the splash screen
        self.parent_root.deiconify()
        self.launch_image_steg_callback(self.parent_root)

    def _launch_audio_steg_app(self):
        """Destroys selection screen and launches main ShadowXApp GUI with audio tab selected."""
        self.destroy()
        # Deiconify the parent root which was hidden for the splash screen
        self.parent_root.deiconify()
        # Launch the app and select the audio tab
        app = self.launch_audio_steg_callback(self.parent_root)
        # Select the audio tab (index 1)
        if hasattr(app, 'notebook'):
            app.notebook.select(1)  # Select the audio tab

    def _launch_video_steg_app(self):
        """Destroys selection screen and launches main ShadowXApp GUI with video tab selected."""
        self.destroy()
        # Deiconify the parent root which was hidden for the splash screen
        self.parent_root.deiconify()
        # Launch the app and select the video tab
        app = self.launch_video_steg_callback(self.parent_root)
        # Select the video tab (index 2)
        if hasattr(app, 'notebook'):
            app.notebook.select(2)  # Select the video tab


class LoginWindow(tk.Toplevel):
    """
    Handles user login and initial setup with hacker-themed UI.
    """
    def __init__(self, parent, launch_callback):
        super().__init__(parent)
        self.parent_root = parent
        self.launch_callback = launch_callback

        self.username = tk.StringVar()
        self.password = tk.StringVar()
        self.remember_me = tk.BooleanVar()

        self.title("Shadow-X Login")
        self.geometry("500x600")
        self.overrideredirect(True) # Remove window decorations
        self.configure(bg="#0f0f0f")

        self.username_entry_widget = None
        self.password_entry_widget = None

        style = ttk.Style()
        style.configure("LoginPanel.TFrame", background="#1a1a1a", borderwidth=0)
        style.configure("LoginLabel.TLabel", background="#1a1a1a", foreground="#00FF9F", font=("Consolas", 12))
        style.configure("LoginEntry.TEntry", fieldbackground="#121212", foreground="#00FF9F", insertbackground="#00FF9F", font=("Consolas", 12))
        style.configure("LoginButton.TButton", foreground="black", background="#00FF9F", font=("Consolas", 14, "bold"), padding=10, borderwidth=0, relief="flat")
        style.map("LoginButton.TButton", background=[("active", "#00CC7F")])
        style.configure("LoginLink.TLabel", background="#1a1a1a", foreground="#8a2be2", font=("Consolas", 10, "underline"))
        style.map("LoginLink.TLabel", foreground=[("active", "#6a1be0")])

        self.create_login_or_register_form()

        # Center the window
        self.update_idletasks()
        x = self.winfo_screenwidth() // 2 - self.winfo_width() // 2
        y = self.winfo_screenheight() // 2 - self.winfo_height() // 2
        self.geometry(f"+{x}+{y}")


    def create_login_or_register_form(self):
        """Dynamically creates either the login or registration form based on user data."""
        # Clear existing widgets
        for widget in self.winfo_children():
            widget.destroy()

        if os.path.exists(USER_DATA_FILE):
            self.title("Shadow-X Login")
            self._create_login_form_widgets()
        else:
            self.title("Shadow-X Register")
            self._create_register_form_widgets()

    def _create_login_form_widgets(self):
        """Creates widgets for the login form."""
        login_frame = ttk.Frame(self, style="LoginPanel.TFrame")
        login_frame.pack(expand=True, padx=40, pady=40, fill="both")

        # Title with hacker theme
        title_frame = tk.Frame(login_frame, bg="#1a1a1a")
        title_frame.pack(pady=(0, 30), fill="x")
        
        tk.Label(title_frame, text="☠️ SHADOW-X ☠️", font=("Consolas", 28, "bold"), fg="#00FF9F", bg="#1a1a1a").pack()
        tk.Label(title_frame, text="🔐 ACCESS CONTROL", font=("Consolas", 14), fg="#8a2be2", bg="#1a1a1a").pack()

        input_frame = tk.Frame(login_frame, bg="#1a1a1a")
        input_frame.pack(pady=20, fill="x")

        # Username section
        tk.Label(input_frame, text="👤 USERNAME", font=("Consolas", 12, "bold"), fg="#00FF9F", bg="#1a1a1a", anchor="w").pack(fill="x", pady=(0, 5))
        # Load remembered username if file exists
        if os.path.exists(USER_DATA_FILE):
            try:
                with open(USER_DATA_FILE, "r") as f:
                    user_data = json.load(f)
                    self.username.set(user_data.get("username", ""))
            except json.JSONDecodeError:
                print("WARNING: user_data.json is corrupted or empty. Starting fresh.")
                # If file is corrupt, treat as new user for practical purposes
                pass

        self.username_entry_widget = ttk.Entry(input_frame, textvariable=self.username, style="LoginEntry.TEntry")
        self.username_entry_widget.pack(pady=(0, 15), fill="x")

        # Password section
        tk.Label(input_frame, text="🔑 PASSWORD", font=("Consolas", 12, "bold"), fg="#00FF9F", bg="#1a1a1a", anchor="w").pack(fill="x", pady=(0, 5))
        self.password_entry_widget = ttk.Entry(input_frame, textvariable=self.password, show="*", style="LoginEntry.TEntry")
        self.password_entry_widget.pack(pady=(0, 20), fill="x")

        # Options frame
        options_frame = tk.Frame(login_frame, bg="#1a1a1a")
        options_frame.pack(fill="x", pady=10)

        tk.Checkbutton(options_frame, text="💾 Remember Credentials", variable=self.remember_me, font=("Consolas", 10),
                            bg="#1a1a1a", fg="#00FF9F", selectcolor="#121212", activebackground="#1a1a1a", activeforeground="#00FF9F").pack(side="left")

        forgot_password_label = tk.Label(options_frame, text="🔓 Reset Access", font=("Consolas", 10), fg="#8a2be2", bg="#1a1a1a", cursor="hand2")
        forgot_password_label.pack(side="right")
        forgot_password_label.bind("<Button-1>", self._handle_forgot_password)

        # Login button
        ttk.Button(login_frame, text="🚀 INITIALIZE SYSTEM", command=self.login, style="LoginButton.TButton").pack(pady=30, fill="x")

        # Register section
        tk.Label(login_frame, text="⚠️ NEW USER DETECTED", font=("Consolas", 10), fg="#FF3131", bg="#1a1a1a").pack(pady=(20, 0))
        register_label = tk.Label(login_frame, text="📝 CREATE ACCOUNT", font=("Consolas", 10, "bold", "underline"), fg="#8a2be2", bg="#1a1a1a", cursor="hand2")
        register_label.pack(pady=(5, 5))
        register_label.bind("<Button-1>", lambda e: self._create_register_form_widgets())

        new_user_label = tk.Label(login_frame, text="🆕 CREATE NEW USER (RESET)", font=("Consolas", 10, "bold", "underline"), fg="#00FF9F", bg="#1a1a1a", cursor="hand2")
        new_user_label.pack(pady=(0, 10))
        new_user_label.bind("<Button-1>", lambda e: self._handle_new_user_reset())

    def _create_register_form_widgets(self):
        """Creates widgets for the registration form."""
        register_frame = ttk.Frame(self, style="LoginPanel.TFrame")
        register_frame.pack(expand=True, padx=40, pady=40, fill="both")

        # Title with hacker theme
        title_frame = tk.Frame(register_frame, bg="#1a1a1a")
        title_frame.pack(pady=(0, 30), fill="x")
        
        tk.Label(title_frame, text="☠️ SHADOW-X ☠️", font=("Consolas", 28, "bold"), fg="#00FF9F", bg="#1a1a1a").pack()
        tk.Label(title_frame, text="📝 USER REGISTRATION", font=("Consolas", 14), fg="#8a2be2", bg="#1a1a1a").pack()

        input_frame = tk.Frame(register_frame, bg="#1a1a1a")
        input_frame.pack(pady=20, fill="x")

        # Username section
        tk.Label(input_frame, text="👤 CREATE USERNAME", font=("Consolas", 12, "bold"), fg="#00FF9F", bg="#1a1a1a", anchor="w").pack(fill="x", pady=(0, 5))
        self.username_entry_widget = ttk.Entry(input_frame, textvariable=self.username, style="LoginEntry.TEntry")
        self.username_entry_widget.pack(pady=(0, 15), fill="x")

        # Password section
        tk.Label(input_frame, text="🔑 CREATE PASSWORD", font=("Consolas", 12, "bold"), fg="#00FF9F", bg="#1a1a1a", anchor="w").pack(fill="x", pady=(0, 5))
        self.password_entry_widget = ttk.Entry(input_frame, textvariable=self.password, show="*", style="LoginEntry.TEntry")
        self.password_entry_widget.pack(pady=(0, 20), fill="x")

        # Register button
        ttk.Button(register_frame, text="💾 CREATE ACCOUNT", command=self.register_user, style="LoginButton.TButton").pack(pady=30, fill="x")

        # Login section
        tk.Label(register_frame, text="🔐 EXISTING USER", font=("Consolas", 10), fg="#00FF9F", bg="#1a1a1a").pack(pady=(20, 0))
        login_label = tk.Label(register_frame, text="🔓 ACCESS LOGIN", font=("Consolas", 10, "bold", "underline"), fg="#8a2be2", bg="#1a1a1a", cursor="hand2")
        login_label.pack(pady=(5, 10))
        login_label.bind("<Button-1>", lambda e: self._create_login_form_widgets())


    def _handle_forgot_password(self, event):
        """Allows user to reset local credentials and create a new user."""
        self._handle_new_user_reset()

    def _handle_new_user_reset(self):
        """Deletes stored credentials and switches to the registration form."""
        confirm = messagebox.askyesno("🆕 Create New User", "This will reset saved credentials and let you register a new user. Continue?")
        if not confirm:
            return
        try:
            if os.path.exists(USER_DATA_FILE):
                os.remove(USER_DATA_FILE)
        except Exception as e:
            messagebox.showerror("❌ SYSTEM ERROR", f"Failed to reset user data: {e}")
            return
        self.username.set("")
        self.password.set("")
        self.create_login_or_register_form()


    def register_user(self):
        """Registers a new user and saves credentials to JSON."""
        uname = self.username_entry_widget.get().strip()
        pwd = self.password_entry_widget.get().strip()

        if not uname or not pwd:
            messagebox.showwarning("⚠️ VALIDATION ERROR", "Please fill both username and password fields.")
            return

        # Simple validation for username/password content if desired
        if ' ' in uname or ' ' in pwd:
            messagebox.showwarning("⚠️ INVALID INPUT", "Username and password cannot contain spaces.")
            return

        self.user_data = {"username": uname, "password": pwd}
        try:
            with open(USER_DATA_FILE, "w") as f:
                json.dump(self.user_data, f)
            messagebox.showinfo("✅ ACCOUNT CREATED", "User registered successfully! Please log in.")
            self.username.set(uname)
            self.password.set("")
            self.create_login_or_register_form() # Switch back to login form
        except Exception as e:
            messagebox.showerror("❌ SYSTEM ERROR", f"Failed to save user data: {e}")

    def login(self):
        """Authenticates user against stored credentials."""
        typed_username = self.username_entry_widget.get().strip()
        typed_password = self.password_entry_widget.get().strip()

        try:
            with open(USER_DATA_FILE, "r") as f:
                stored = json.load(f)

            if typed_password == stored.get("password") and typed_username == stored.get("username"):
                self.destroy() # Close the login window
                self.launch_callback(self.parent_root) # Launch the main selection screen
            else:
                messagebox.showerror("❌ ACCESS DENIED", "Wrong username or password!")
        except FileNotFoundError:
            messagebox.showerror("❌ USER NOT FOUND", "User data file not found. Please register first.")
        except json.JSONDecodeError:
            messagebox.showerror("❌ CORRUPTED DATA", "User data file is corrupted. Please re-register.")
            os.remove(USER_DATA_FILE) # Remove corrupted file
            self.create_login_or_register_form() # Show registration form again
        except Exception as e:
            messagebox.showerror("❌ SYSTEM ERROR", f"An unexpected error occurred during login: {e}")


class ShadowXApp:
    """
    The main Steganography Application GUI.
    """
    def __init__(self, root):
        self.root = root
        self.root.title("☠️ Shadow-X")
        self.root.geometry("1100x720")
        self.root.configure(bg="#0f0f0f")
        # Ensure the main app window is centered
        self.root.update_idletasks()
        x = self.root.winfo_screenwidth() // 2 - self.root.winfo_width() // 2
        y = self.root.winfo_screenheight() // 2 - self.root.winfo_height() // 2
        self.root.geometry(f"+{x}+{y}")

        self.image_path = None
        self.processed_image = None # This will hold the PIL Image object after processing
        self.num_bits = tk.IntVar(value=1)
        self.password = tk.StringVar()

        # Email variables
        self.sender_email = tk.StringVar(value="")
        self.sender_password = tk.StringVar(value="")
        self.receiver_email = tk.StringVar(value="")
        self.email_subject = tk.StringVar(value="📡 Shadow-X Dispatch")

        # Audio variables
        self.audio_path = None
        self.processed_audio_path = None
        self.audio_num_bits = tk.IntVar(value=1)
        self.audio_password = tk.StringVar()
        
        # Video variables
        self.video_path = None
        self.processed_video_path = None
        self.video_num_bits = tk.IntVar(value=2)
        self.video_password = tk.StringVar()

        # Entry widgets for email, stored for direct access
        self.sender_email_entry = None
        self.sender_password_entry = None
        self.receiver_email_entry = None
        self.email_subject_entry = None

        # PhotoImage objects to prevent garbage collection
        self.encode_photo = None
        self.decode_photo = None
        self.email_photo = None
        self.all_photo_images = [] # Additional list to hold all PhotoImage references

        # Status Label for long operations
        self.status_label = tk.Label(self.root, text="Status: Idle", bg="#0f0f0f", fg="#FFD700", font=("Consolas", 10))
        self.status_label.pack(side="bottom", fill="x", pady=5)

        self.setup_ui()

    def _run_in_thread(self, target_function, *args, **kwargs):
        """
        Helper to run a function in a separate thread to keep the GUI responsive.
        It updates a status label and handles errors gracefully.
        """
        def wrapper():
            # Update status on the main thread
            self.root.after(0, lambda: self.status_label.config(text=f"Status: Running {target_function.__name__.replace('_gui', '')}..."))
            try:
                # Call the actual function
                target_function(*args, **kwargs)
            except Exception as e:
                # Schedule error message on the main Tkinter thread
                self.root.after(0, lambda: messagebox.showerror("Operation Error", f"An error occurred during {target_function.__name__.replace('_gui', '')}: {e}"))
                print(f"ERROR: Exception in thread for {target_function.__name__}: {e}")
            finally:
                # Schedule status clear on the main Tkinter thread
                self.root.after(0, lambda: self.status_label.config(text="Status: Idle"))

        thread = threading.Thread(target=wrapper)
        thread.daemon = True # Allows the main program to exit even if this thread is still running
        thread.start()


    def setup_ui(self):
        """Sets up the main application GUI with themed notebooks and tabs."""
        style = ttk.Style()
        style.theme_use("clam") # A modern theme available in Tkinter

        # Configure Notebook (Tabs)
        style.configure("TNotebook", background="#0f0f0f", borderwidth=0)
        style.configure("TNotebook.Tab", background="#1a1a1a", foreground="#00FF9F",
                        font=("Consolas", 11, "bold"), padding=[10, 5])
        style.map("TNotebook.Tab", background=[("selected", "#121212")],
                  foreground=[("selected", "#FF3131")])

        # Configure Frames, Labels, and Buttons
        style.configure("TFrame", background="#0f0f0f", borderwidth=0)
        style.configure("TLabel", background="#0f0f0f", foreground="#00FF9F", font=("Consolas", 10))
        style.configure("TButton", foreground="#00FF9F", font=("Consolas", 10, "bold"),
                        background="#1a1a1a", borderwidth=0, focuscolor="#00FF9F")
        style.map("TButton", background=[("active", "#333333")]) # Active (hover) color

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True)

        self.encode_frame = ttk.Frame(self.notebook)
        self.audio_frame = ttk.Frame(self.notebook)
        self.video_frame = ttk.Frame(self.notebook)
        self.email_frame = ttk.Frame(self.notebook)

        self.notebook.add(self.encode_frame, text="📸 Image")
        self.notebook.add(self.audio_frame, text="🎧 Audio")
        self.notebook.add(self.video_frame, text="🎬 Video")
        self.notebook.add(self.email_frame, text="📡 Dispatch")

        self.encode_tab()
        self.audio_tab()
        self.video_tab()
        self.email_tab()

    def encode_tab(self):
        """Sets up the GUI for the 'Image' tab with inject/extract sub-tabs."""
        main_frame = tk.Frame(self.encode_frame, bg="#0f0f0f")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Create notebook for image inject/extract
        image_notebook = ttk.Notebook(main_frame)
        image_notebook.pack(fill="both", expand=True)

        # Image Inject Frame
        image_inject_frame = ttk.Frame(image_notebook)
        image_extract_frame = ttk.Frame(image_notebook)

        image_notebook.add(image_inject_frame, text="📸 Inject Image")
        image_notebook.add(image_extract_frame, text="📸 Extract Image")

        # Image Inject Tab
        inject_main_frame = tk.Frame(image_inject_frame, bg="#0f0f0f")
        inject_main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        left_panel = tk.Frame(inject_main_frame, bg="#1a1a1a")
        left_panel.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(left_panel, text="📸 Image Controls", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))

        # Load image button
        tk.Button(left_panel, text="📸 Load Image", command=lambda: self._run_in_thread(self.load_image_gui),
                  bg="#121212", fg="#00FF9F", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Image info label
        self.image_info_label = tk.Label(left_panel, text="No image loaded", fg="#00FF9F", bg="#1a1a1a",
                                         font=("Consolas", 9), wraplength=200, justify="left")
        self.image_info_label.pack(fill="x", pady=10)

        # LSB depth
        tk.Label(left_panel, text="🔧 LSB Bits:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Spinbox(left_panel, from_=1, to=4, textvariable=self.num_bits,
                   font=("Consolas", 10), width=5, bg="#1a1a1a", fg="#00FF9F",
                   insertbackground="#00FF9F", buttonbackground="#333333", justify="center").pack(pady=5)

        # Password
        tk.Label(left_panel, text="🔐 Password:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Entry(left_panel, textvariable=self.password, show="*",
                 font=("Consolas", 10), bg="#121212", fg="#00FF9F",
                 insertbackground="#00FF9F").pack(fill="x", pady=5)

        # Inject button
        tk.Button(left_panel, text="📸 Inject Image", command=lambda: self._run_in_thread(self.hide_message),
                  bg="#FF3131", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=10)

        # Save button
        tk.Button(left_panel, text="💾 Save Image", command=self.save_image,
                  bg="#8a2be2", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Guide button
        tk.Button(left_panel, text="📋 Guide", command=self.show_workflow_guide,
                  bg="#00FF9F", fg="black", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Right panel for message input and image preview
        right_panel = tk.Frame(inject_main_frame, bg="#1a1a1a")
        right_panel.pack(side="right", fill="both", expand=True)

        # Top section for message input
        message_frame = tk.Frame(right_panel, bg="#1a1a1a")
        message_frame.pack(fill="x", pady=(0, 10))

        tk.Label(message_frame, text="💬 Secret Message", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.message_box = scrolledtext.ScrolledText(
            message_frame, height=8, bg="#121212", fg="#00FF9F",
            insertbackground="#00FF9F", font=("Consolas", 10),
            padx=5, pady=5, borderwidth=1, relief="solid", highlightbackground="#00FF9F"
        )
        self.message_box.pack(fill="x", padx=5)

        # Bottom section for image preview
        preview_frame = tk.Frame(right_panel, bg="#1a1a1a")
        preview_frame.pack(fill="both", expand=True)

        tk.Label(preview_frame, text="📸 Image Preview", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.encode_canvas = tk.Canvas(preview_frame, bg="#000000", width=350, height=250, 
                                       highlightthickness=1, highlightbackground="#00FF9F")
        self.encode_canvas.pack(fill="both", expand=True, padx=5)

        # Image Extract Tab
        extract_main_frame = tk.Frame(image_extract_frame, bg="#0f0f0f")
        extract_main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        extract_left_panel = tk.Frame(extract_main_frame, bg="#1a1a1a")
        extract_left_panel.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(extract_left_panel, text="📸 Image Extraction", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))

        # Load image for extraction
        tk.Button(extract_left_panel, text="📸 Load Image", command=lambda: self._run_in_thread(self.load_image_gui),
                  bg="#121212", fg="#00FF9F", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Image info for extraction
        self.image_extract_info_label = tk.Label(extract_left_panel, text="No image loaded", fg="#00FF9F", bg="#1a1a1a",
                                                 font=("Consolas", 9), wraplength=200, justify="left")
        self.image_extract_info_label.pack(fill="x", pady=10)

        # LSB depth for extraction
        tk.Label(extract_left_panel, text="🔧 LSB Bits:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Spinbox(extract_left_panel, from_=1, to=4, textvariable=self.num_bits,
                   font=("Consolas", 10), width=5, bg="#1a1a1a", fg="#00FF9F",
                   insertbackground="#00FF9F", buttonbackground="#333333", justify="center").pack(pady=5)

        # Password for extraction
        tk.Label(extract_left_panel, text="🔐 Password:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Entry(extract_left_panel, textvariable=self.password, show="*",
                 font=("Consolas", 10), bg="#121212", fg="#00FF9F",
                 insertbackground="#00FF9F").pack(fill="x", pady=5)

        # Extract button
        tk.Button(extract_left_panel, text="📸 Extract Image", command=lambda: self._run_in_thread(self.extract_message),
                  bg="#8a2be2", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=10)

        # Test button
        tk.Button(extract_left_panel, text="🧪 Test Image", command=self.test_steganography,
                  bg="#00FF9F", fg="black", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Guide button
        tk.Button(extract_left_panel, text="📋 Guide", command=self.show_workflow_guide,
                  bg="#FF3131", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Right panel for extracted message and image preview
        extract_right_panel = tk.Frame(extract_main_frame, bg="#1a1a1a")
        extract_right_panel.pack(side="right", fill="both", expand=True)

        # Top section for extracted message
        message_frame = tk.Frame(extract_right_panel, bg="#1a1a1a")
        message_frame.pack(fill="x", pady=(0, 10))

        tk.Label(message_frame, text="👁️‍🗨️ Extracted Message", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.output_box = scrolledtext.ScrolledText(
            message_frame, height=8, bg="#121212", fg="#00FF9F",
            insertbackground="#00FF9F", font=("Consolas", 10),
            padx=5, pady=5, borderwidth=1, relief="solid", highlightbackground="#00FF9F"
        )
        self.output_box.pack(fill="x", padx=5)

        # Bottom section for image preview
        preview_frame = tk.Frame(extract_right_panel, bg="#1a1a1a")
        preview_frame.pack(fill="both", expand=True)

        tk.Label(preview_frame, text="📸 Image Preview", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.decode_canvas = tk.Canvas(preview_frame, bg="#000000", width=350, height=250, 
                                       highlightthickness=1, highlightbackground="#00FF9F")
        self.decode_canvas.pack(fill="both", expand=True, padx=5)



    def email_tab(self):
        """Sets up the GUI for the 'Dispatch' (Email) tab."""
        main_frame = tk.Frame(self.email_frame, bg="#0f0f0f")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        left_panel = tk.Frame(main_frame, bg="#1a1a1a")
        left_panel.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(left_panel, text="📧 Dispatch Settings", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))

        email_grid_frame = tk.Frame(left_panel, bg="#1a1a1a")
        email_grid_frame.pack(fill="x", padx=10, pady=10)

        labels = ["📨 From:", "🔐 Password:", "🎯 Target Email:", "📝 Subject:"]

        self.sender_email_entry = tk.Entry(email_grid_frame, textvariable=self.sender_email,
                                             font=("Consolas", 10), bg="#121212", fg="#00FF9F", insertbackground="#00FF9F")
        self.sender_password_entry = tk.Entry(email_grid_frame, textvariable=self.sender_password,
                                              font=("Consolas", 10), bg="#121212", fg="#00FF9F", insertbackground="#00FF9F", show="*")
        self.receiver_email_entry = tk.Entry(email_grid_frame, textvariable=self.receiver_email,
                                             font=("Consolas", 10), bg="#121212", fg="#00FF9F", insertbackground="#00FF9F")
        self.email_subject_entry = tk.Entry(email_grid_frame, textvariable=self.email_subject,
                                             font=("Consolas", 10), bg="#121212", fg="#00FF9F", insertbackground="#00FF9F")

        entry_widgets_list = [self.sender_email_entry, self.sender_password_entry,
                              self.receiver_email_entry, self.email_subject_entry]

        for i, (label_text, entry_widget) in enumerate(zip(labels, entry_widgets_list)):
            tk.Label(email_grid_frame, text=label_text, bg="#1a1a1a", fg="#00FF9F",
                     font=("Consolas", 10)).grid(row=i, column=0, sticky="w", pady=5)
            entry_widget.grid(row=i, column=1, sticky="ew", padx=(5, 0), pady=5)

        email_grid_frame.grid_columnconfigure(1, weight=1)

        button_frame = tk.Frame(left_panel, bg="#1a1a1a")
        button_frame.pack(fill="x", pady=10, padx=10)
        tk.Button(button_frame, text="📂 Load Image", command=lambda: self._run_in_thread(self.load_image_gui),
                  bg="#121212", fg="#00FF9F", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)
        tk.Button(button_frame, text="📡 Fire Mail Packet", command=lambda: self._run_in_thread(self.send_email),
                  bg="#8a2be2", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        right_panel = tk.Frame(main_frame, bg="#1a1a1a")
        right_panel.pack(side="right", fill="both", expand=True)

        tk.Label(right_panel, text="🖼️ Attachment Preview", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        self.email_canvas = tk.Canvas(right_panel, bg="#000000", width=450, height=450, highlightthickness=1, highlightbackground="#00FF9F")
        self.email_canvas.pack(fill="both", expand=True)

    def audio_tab(self):
        """Sets up the GUI for the 'Audio' tab."""
        main_frame = tk.Frame(self.audio_frame, bg="#0f0f0f")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Create notebook for audio inject/extract
        audio_notebook = ttk.Notebook(main_frame)
        audio_notebook.pack(fill="both", expand=True)

        # Audio Inject Frame
        audio_inject_frame = ttk.Frame(audio_notebook)
        audio_extract_frame = ttk.Frame(audio_notebook)

        audio_notebook.add(audio_inject_frame, text="🎵 Inject Audio")
        audio_notebook.add(audio_extract_frame, text="🎵 Extract Audio")

        # Audio Inject Tab
        inject_main_frame = tk.Frame(audio_inject_frame, bg="#0f0f0f")
        inject_main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        left_panel = tk.Frame(inject_main_frame, bg="#1a1a1a")
        left_panel.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(left_panel, text="🎵 Audio Controls", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))

        # Load audio button
        tk.Button(left_panel, text="🎵 Load Audio", command=lambda: self._run_in_thread(self.load_audio_gui),
                  bg="#121212", fg="#00FF9F", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Audio info label
        self.audio_info_label = tk.Label(left_panel, text="No audio loaded", fg="#00FF9F", bg="#1a1a1a",
                                         font=("Consolas", 9), wraplength=200, justify="left")
        self.audio_info_label.pack(fill="x", pady=10)

        # LSB depth
        tk.Label(left_panel, text="🔧 LSB Bits:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Spinbox(left_panel, from_=1, to=4, textvariable=self.audio_num_bits,
                   font=("Consolas", 10), width=5, bg="#1a1a1a", fg="#00FF9F",
                   insertbackground="#00FF9F", buttonbackground="#333333", justify="center").pack(pady=5)

        # Password
        tk.Label(left_panel, text="🔐 Password:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Entry(left_panel, textvariable=self.audio_password, show="*",
                 font=("Consolas", 10), bg="#121212", fg="#00FF9F",
                 insertbackground="#00FF9F").pack(fill="x", pady=5)

        # Inject button
        tk.Button(left_panel, text="🎵 Inject Audio", command=lambda: self._run_in_thread(self.hide_message_in_audio),
                  bg="#FF3131", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=10)

        # Guide button
        tk.Button(left_panel, text="📋 Guide", command=self.show_workflow_guide,
                  bg="#00FF9F", fg="black", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Right panel for message input and audio preview
        right_panel = tk.Frame(inject_main_frame, bg="#1a1a1a")
        right_panel.pack(side="right", fill="both", expand=True)

        # Top section for message input
        message_frame = tk.Frame(right_panel, bg="#1a1a1a")
        message_frame.pack(fill="x", pady=(0, 10))

        tk.Label(message_frame, text="💬 Secret Message", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.audio_message_box = scrolledtext.ScrolledText(
            message_frame, height=8, bg="#121212", fg="#00FF9F",
            insertbackground="#00FF9F", font=("Consolas", 10),
            padx=5, pady=5, borderwidth=1, relief="solid", highlightbackground="#00FF9F"
        )
        self.audio_message_box.pack(fill="x", padx=5)

        # Bottom section for audio preview
        preview_frame = tk.Frame(right_panel, bg="#1a1a1a")
        preview_frame.pack(fill="both", expand=True)

        tk.Label(preview_frame, text="🎵 Audio Preview", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        # Audio preview canvas (for waveform visualization)
        self.audio_inject_canvas = tk.Canvas(preview_frame, bg="#000000", width=400, height=200, 
                                             highlightthickness=1, highlightbackground="#00FF9F")
        self.audio_inject_canvas.pack(fill="both", expand=True, padx=5)
        
        # Draw placeholder waveform
        self.draw_placeholder_waveform(self.audio_inject_canvas)
        
        # Audio preview info label
        self.audio_preview_label = tk.Label(preview_frame, text="No audio loaded", fg="#00FF9F", bg="#1a1a1a",
                                           font=("Consolas", 9), wraplength=350, justify="center")
        self.audio_preview_label.pack(fill="x", pady=5)

        # Audio Extract Tab
        extract_main_frame = tk.Frame(audio_extract_frame, bg="#0f0f0f")
        extract_main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        extract_left_panel = tk.Frame(extract_main_frame, bg="#1a1a1a")
        extract_left_panel.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(extract_left_panel, text="🎵 Audio Extraction", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))

        # Load audio for extraction
        tk.Button(extract_left_panel, text="🎵 Load Audio", command=lambda: self._run_in_thread(self.load_audio_gui),
                  bg="#121212", fg="#00FF9F", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Audio info for extraction
        self.audio_extract_info_label = tk.Label(extract_left_panel, text="No audio loaded", fg="#00FF9F", bg="#1a1a1a",
                                                 font=("Consolas", 9), wraplength=200, justify="left")
        self.audio_extract_info_label.pack(fill="x", pady=10)

        # LSB depth for extraction
        tk.Label(extract_left_panel, text="🔧 LSB Bits:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Spinbox(extract_left_panel, from_=1, to=4, textvariable=self.audio_num_bits,
                   font=("Consolas", 10), width=5, bg="#1a1a1a", fg="#00FF9F",
                   insertbackground="#00FF9F", buttonbackground="#333333", justify="center").pack(pady=5)

        # Password for extraction
        tk.Label(extract_left_panel, text="🔐 Password:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Entry(extract_left_panel, textvariable=self.audio_password, show="*",
                 font=("Consolas", 10), bg="#121212", fg="#00FF9F",
                 insertbackground="#00FF9F").pack(fill="x", pady=5)

        # Extract button
        tk.Button(extract_left_panel, text="🎵 Extract Audio", command=lambda: self._run_in_thread(self.extract_message_from_audio),
                  bg="#8a2be2", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=10)

        # Test button
        tk.Button(extract_left_panel, text="🧪 Test Audio", command=self.test_steganography,
                  bg="#00FF9F", fg="black", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Guide button
        tk.Button(extract_left_panel, text="📋 Guide", command=self.show_workflow_guide,
                  bg="#FF3131", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Right panel for extracted message and audio preview
        extract_right_panel = tk.Frame(extract_main_frame, bg="#1a1a1a")
        extract_right_panel.pack(side="right", fill="both", expand=True)

        # Top section for extracted message
        message_frame = tk.Frame(extract_right_panel, bg="#1a1a1a")
        message_frame.pack(fill="x", pady=(0, 10))

        tk.Label(message_frame, text="👁️‍🗨️ Extracted Message", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.audio_output_box = scrolledtext.ScrolledText(
            message_frame, height=8, bg="#121212", fg="#00FF9F",
            insertbackground="#00FF9F", font=("Consolas", 10),
            padx=5, pady=5, borderwidth=1, relief="solid", highlightbackground="#00FF9F"
        )
        self.audio_output_box.pack(fill="x", padx=5)

        # Bottom section for audio preview
        preview_frame = tk.Frame(extract_right_panel, bg="#1a1a1a")
        preview_frame.pack(fill="both", expand=True)

        tk.Label(preview_frame, text="🎵 Audio Preview", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        # Audio preview canvas (for waveform visualization)
        self.audio_extract_canvas = tk.Canvas(preview_frame, bg="#000000", width=400, height=200, 
                                              highlightthickness=1, highlightbackground="#00FF9F")
        self.audio_extract_canvas.pack(fill="both", expand=True, padx=5)
        
        # Draw placeholder waveform
        self.draw_placeholder_waveform(self.audio_extract_canvas)
        
        # Audio preview info label
        self.audio_extract_preview_label = tk.Label(preview_frame, text="No audio loaded", fg="#00FF9F", bg="#1a1a1a",
                                                   font=("Consolas", 9), wraplength=350, justify="center")
        self.audio_extract_preview_label.pack(fill="x", pady=5)

    def video_tab(self):
        """Sets up the GUI for the 'Video' tab with inject/extract sub-tabs."""
        main_frame = tk.Frame(self.video_frame, bg="#0f0f0f")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Create notebook for video inject/extract
        video_notebook = ttk.Notebook(main_frame)
        video_notebook.pack(fill="both", expand=True)

        # Video Inject Frame
        video_inject_frame = ttk.Frame(video_notebook)
        video_extract_frame = ttk.Frame(video_notebook)

        video_notebook.add(video_inject_frame, text="🎬 Inject Video")
        video_notebook.add(video_extract_frame, text="🎬 Extract Video")

        # Video Inject Tab
        inject_main_frame = tk.Frame(video_inject_frame, bg="#0f0f0f")
        inject_main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        left_panel = tk.Frame(inject_main_frame, bg="#1a1a1a")
        left_panel.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(left_panel, text="🎬 Video Controls", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))

        # Load video button
        tk.Button(left_panel, text="🎬 Load Video", command=lambda: self._run_in_thread(self.load_video_gui),
                  bg="#121212", fg="#00FF9F", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Video info label
        self.video_info_label = tk.Label(left_panel, text="No video loaded", fg="#00FF9F", bg="#1a1a1a",
                                         font=("Consolas", 9), wraplength=200, justify="left")
        self.video_info_label.pack(fill="x", pady=10)

        # LSB depth
        tk.Label(left_panel, text="🔧 LSB Bits:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Spinbox(left_panel, from_=1, to=4, textvariable=self.video_num_bits,
                   font=("Consolas", 10), width=5, bg="#1a1a1a", fg="#00FF9F",
                   insertbackground="#00FF9F", buttonbackground="#333333", justify="center").pack(pady=5)

        # Password
        tk.Label(left_panel, text="🔐 Password:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Entry(left_panel, textvariable=self.video_password, show="*",
                 font=("Consolas", 10), bg="#121212", fg="#00FF9F",
                 insertbackground="#00FF9F").pack(fill="x", pady=5)

        # Inject button
        tk.Button(left_panel, text="🎬 Inject Video", command=lambda: self._run_in_thread(self.hide_message_in_video),
                  bg="#FF3131", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=10)

        # Save button
        tk.Button(left_panel, text="💾 Save Video", command=self.save_video,
                  bg="#8a2be2", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Guide button
        tk.Button(left_panel, text="📋 Guide", command=self.show_workflow_guide,
                  bg="#00FF9F", fg="black", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Right panel for message input and video preview
        right_panel = tk.Frame(inject_main_frame, bg="#1a1a1a")
        right_panel.pack(side="right", fill="both", expand=True)

        # Top section for message input
        message_frame = tk.Frame(right_panel, bg="#1a1a1a")
        message_frame.pack(fill="x", pady=(0, 10))

        tk.Label(message_frame, text="💬 Secret Message", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.video_message_box = scrolledtext.ScrolledText(
            message_frame, height=8, bg="#121212", fg="#00FF9F",
            insertbackground="#00FF9F", font=("Consolas", 10),
            padx=5, pady=5, borderwidth=1, relief="solid", highlightbackground="#00FF9F"
        )
        self.video_message_box.pack(fill="x", padx=5)

        # Bottom section for video preview
        preview_frame = tk.Frame(right_panel, bg="#1a1a1a")
        preview_frame.pack(fill="both", expand=True)

        tk.Label(preview_frame, text="🎬 Video Preview", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        # Video preview canvas
        self.video_inject_canvas = tk.Canvas(preview_frame, bg="#000000", width=400, height=200, 
                                             highlightthickness=1, highlightbackground="#00FF9F")
        self.video_inject_canvas.pack(fill="both", expand=True, padx=5)
        
        # Video preview info label
        self.video_preview_label = tk.Label(preview_frame, text="No video loaded", fg="#00FF9F", bg="#1a1a1a",
                                           font=("Consolas", 9), wraplength=350, justify="center")
        self.video_preview_label.pack(fill="x", pady=5)

        # Video Extract Tab
        extract_main_frame = tk.Frame(video_extract_frame, bg="#0f0f0f")
        extract_main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        extract_left_panel = tk.Frame(extract_main_frame, bg="#1a1a1a")
        extract_left_panel.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(extract_left_panel, text="🎬 Video Extraction", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))

        # Load video for extraction
        tk.Button(extract_left_panel, text="🎬 Load Video", command=lambda: self._run_in_thread(self.load_video_gui),
                  bg="#121212", fg="#00FF9F", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Video info for extraction
        self.video_extract_info_label = tk.Label(extract_left_panel, text="No video loaded", fg="#00FF9F", bg="#1a1a1a",
                                                 font=("Consolas", 9), wraplength=200, justify="left")
        self.video_extract_info_label.pack(fill="x", pady=10)

        # LSB depth for extraction
        tk.Label(extract_left_panel, text="🔧 LSB Bits:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Spinbox(extract_left_panel, from_=1, to=4, textvariable=self.video_num_bits,
                   font=("Consolas", 10), width=5, bg="#1a1a1a", fg="#00FF9F",
                   insertbackground="#00FF9F", buttonbackground="#333333", justify="center").pack(pady=5)

        # Password for extraction
        tk.Label(extract_left_panel, text="🔐 Password:", bg="#1a1a1a", fg="#00FF9F",
                 font=("Consolas", 10)).pack(pady=5)
        tk.Entry(extract_left_panel, textvariable=self.video_password, show="*",
                 font=("Consolas", 10), bg="#121212", fg="#00FF9F",
                 insertbackground="#00FF9F").pack(fill="x", pady=5)

        # Extract button
        tk.Button(extract_left_panel, text="🎬 Extract Video", command=lambda: self._run_in_thread(self.extract_message_from_video),
                  bg="#8a2be2", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=10)

        # Test button
        tk.Button(extract_left_panel, text="🧪 Test Video", command=self.test_steganography,
                  bg="#00FF9F", fg="black", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Guide button
        tk.Button(extract_left_panel, text="📋 Guide", command=self.show_workflow_guide,
                  bg="#FF3131", fg="white", font=("Consolas", 10, "bold")).pack(fill="x", pady=5)

        # Right panel for extracted message and video preview
        extract_right_panel = tk.Frame(extract_main_frame, bg="#1a1a1a")
        extract_right_panel.pack(side="right", fill="both", expand=True)

        # Top section for extracted message
        message_frame = tk.Frame(extract_right_panel, bg="#1a1a1a")
        message_frame.pack(fill="x", pady=(0, 10))

        tk.Label(message_frame, text="👁️‍🗨️ Extracted Message", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        self.video_output_box = scrolledtext.ScrolledText(
            message_frame, height=8, bg="#121212", fg="#00FF9F",
            insertbackground="#00FF9F", font=("Consolas", 10),
            padx=5, pady=5, borderwidth=1, relief="solid", highlightbackground="#00FF9F"
        )
        self.video_output_box.pack(fill="x", padx=5)

        # Bottom section for video preview
        preview_frame = tk.Frame(extract_right_panel, bg="#1a1a1a")
        preview_frame.pack(fill="both", expand=True)

        tk.Label(preview_frame, text="🎬 Video Preview", fg="#00FF9F", bg="#1a1a1a",
                 font=("Consolas", 12, "bold")).pack(pady=(0, 10))
        
        # Video preview canvas
        self.video_extract_canvas = tk.Canvas(preview_frame, bg="#000000", width=400, height=200, 
                                              highlightthickness=1, highlightbackground="#00FF9F")
        self.video_extract_canvas.pack(fill="both", expand=True, padx=5)
        
        # Video preview info label
        self.video_extract_preview_label = tk.Label(preview_frame, text="No video loaded", fg="#00FF9F", bg="#1a1a1a",
                                                   font=("Consolas", 9), wraplength=350, justify="center")
        self.video_extract_preview_label.pack(fill="x", pady=5)

    def load_image_gui(self):
        """
        Opens a file dialog to load an image and then updates info labels.
        This function is designed to be run in a separate thread.
        """
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.bmp *.jpg *.jpeg")])
        if file_path:
            self.image_path = file_path
            print(f"DEBUG: Loaded image path: {self.image_path}")
            
            # Check file format and warn user
            file_extension = os.path.splitext(file_path)[1].lower()
            if file_extension in ('.jpg', '.jpeg'):
                self.root.after(0, lambda: messagebox.showwarning("Image Format Warning",
                                                                "You have loaded a JPEG image. JPEG is a 'lossy' format that can corrupt hidden messages. "
                                                                "For reliable steganography, please use PNG or BMP images."))

            # Get image info for display
            try:
                with Image.open(file_path) as img:
                    width, height = img.size
                    file_size = os.path.getsize(file_path) / 1024  # KB
                    
                    info_text = f"Image File: {os.path.basename(file_path)}\n"
                    info_text += f"Dimensions: {width}x{height} pixels\n"
                    info_text += f"Format: {img.format}\n"
                    info_text += f"Mode: {img.mode}\n"
                    info_text += f"File Size: {file_size:.1f} KB\n"
                    info_text += f"Path: {os.path.dirname(file_path)}"
                    
                    # Update both inject and extract info labels
                    self.root.after(0, lambda: self.image_info_label.config(text=info_text))
                    self.root.after(0, lambda: self.image_extract_info_label.config(text=info_text))
                    
                    # Also display the image on canvas
                    self.root.after(0, lambda: self.display_image(file_path))
                    # Also update the other canvas for consistency
                    self.root.after(0, lambda: self.display_image_on_both_canvases(file_path))
                    
            except Exception as e:
                error_text = f"Error reading image file: {e}"
                self.root.after(0, lambda: self.image_info_label.config(text=error_text))
                self.root.after(0, lambda: self.image_extract_info_label.config(text=error_text))
                print(f"ERROR: Failed to read image file info: {e}")
        else:
            print("DEBUG: Image loading cancelled by user.")

    def draw_placeholder_waveform(self, canvas):
        """Draws a placeholder waveform on the audio canvas."""
        canvas.delete("all")
        
        # Get canvas dimensions
        width = canvas.winfo_width() if canvas.winfo_width() > 1 else 400
        height = canvas.winfo_height() if canvas.winfo_height() > 1 else 200
        
        # Draw a simple sine wave pattern
        center_y = height // 2
        amplitude = height // 4
        
        # Draw multiple sine wave cycles
        points = []
        for x in range(0, width, 2):
            # Create a sine wave with some variation
            y = center_y + int(amplitude * math.sin(x * 0.02) * math.sin(x * 0.01))
            points.extend([x, y])
        
        if len(points) >= 4:
            canvas.create_line(points, fill="#00FF9F", width=2, smooth=True)
        
        # Add some decorative elements
        canvas.create_text(width//2, height//2, text="🎵 Audio Waveform", 
                         fill="#00FF9F", font=("Consolas", 12, "bold"))
        canvas.create_text(width//2, height//2 + 30, text="Load audio file to see waveform", 
                         fill="#8a2be2", font=("Consolas", 8))

    def draw_audio_waveform(self, canvas, duration):
        """Draws a simple waveform representation based on audio duration."""
        canvas.delete("all")
        
        # Get canvas dimensions
        width = canvas.winfo_width() if canvas.winfo_width() > 1 else 400
        height = canvas.winfo_height() if canvas.winfo_height() > 1 else 200
        
        # Draw a more complex waveform based on duration
        center_y = height // 2
        amplitude = height // 3
        
        # Create a more realistic waveform pattern
        points = []
        for x in range(0, width, 3):
            # Create a complex wave pattern
            time_factor = x / width * duration
            wave1 = math.sin(time_factor * 2) * 0.5
            wave2 = math.sin(time_factor * 5) * 0.3
            wave3 = math.sin(time_factor * 0.5) * 0.2
            
            y = center_y + int(amplitude * (wave1 + wave2 + wave3))
            points.extend([x, y])
        
        if len(points) >= 4:
            canvas.create_line(points, fill="#00FF9F", width=2, smooth=True)
        
        # Add audio info
        canvas.create_text(width//2, 20, text=f"🎵 Audio Duration: {duration:.1f}s", 
                         fill="#00FF9F", font=("Consolas", 10, "bold"))
        canvas.create_text(width//2, height - 20, text="Audio file loaded successfully", 
                         fill="#8a2be2", font=("Consolas", 8))

    def display_image_on_both_canvases(self, file_path):
        """Displays the same image on both encode and decode canvases."""
        try:
            img = Image.open(file_path)
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Calculate aspect ratio for 350x250 canvas
            img_ratio = img.width / img.height
            canvas_ratio = 350 / 250
            
            if img_ratio > canvas_ratio:
                new_width = 350
                new_height = int(350 / img_ratio)
            else:
                new_height = 250
                new_width = int(250 * img_ratio)
            
            img = img.resize((new_width, new_height), Image.LANCZOS)
            
            # Create PhotoImage for encode canvas
            encode_photo = ImageTk.PhotoImage(img)
            self.encode_photo = encode_photo
            self.all_photo_images.append(encode_photo)
            
            # Create PhotoImage for decode canvas
            decode_photo = ImageTk.PhotoImage(img)
            self.decode_photo = decode_photo
            self.all_photo_images.append(decode_photo)
            
            # Update encode canvas
            self.encode_canvas.delete("all")
            self.encode_canvas.create_image(
                175, 125,  # Center of 350x250 canvas
                anchor="center",
                image=self.encode_photo
            )
            
            # Update decode canvas
            self.decode_canvas.delete("all")
            self.decode_canvas.create_image(
                175, 125,  # Center of 350x250 canvas
                anchor="center",
                image=self.decode_photo
            )
            
            print(f"DEBUG: Updated both canvases with image: {os.path.basename(file_path)}")
            
        except Exception as e:
            print(f"ERROR: Failed to display image on both canvases: {e}")

    def display_image(self, path_or_image):
        """
        Displays an image on the currently active canvas.
        Handles both file paths and PIL Image objects.
        Ensures PhotoImage persists to prevent garbage collection.
        This function **MUST** be called on the main Tkinter thread (e.g., via root.after()).
        """
        img = None
        try:
            if isinstance(path_or_image, str):
                img = Image.open(path_or_image)
            else:
                img = path_or_image

            # Convert to RGB for display consistency (drops alpha if present)
            if img.mode != 'RGB':
                print(f"DEBUG: Converting image from {img.mode} to RGB for display.")
                img = img.convert('RGB')

            current_tab_id = self.notebook.select()
            current_tab_text = self.notebook.tab(current_tab_id, "text")

            canvas_to_use = None
            photo_storage_var_name = None
            max_width, max_height = 0, 0

            if "Image" in current_tab_text:
                # For image tab, we need to determine which sub-tab is active
                # Get the current sub-notebook tab
                try:
                    # Find the image notebook within the current tab
                    image_notebook = None
                    for child in self.encode_frame.winfo_children():
                        if isinstance(child, ttk.Notebook):
                            image_notebook = child
                            break
                    
                    if image_notebook:
                        current_sub_tab = image_notebook.tab(image_notebook.select(), "text")
                        print(f"DEBUG: Current sub-tab: {current_sub_tab}")
                        if "Inject" in current_sub_tab:
                            canvas_to_use = self.encode_canvas
                            photo_storage_var_name = 'encode_photo'
                            max_width, max_height = 350, 250
                            print("DEBUG: Using encode canvas for inject tab")
                        elif "Extract" in current_sub_tab:
                            canvas_to_use = self.decode_canvas
                            photo_storage_var_name = 'decode_photo'
                            max_width, max_height = 350, 250
                            print("DEBUG: Using decode canvas for extract tab")
                        else:
                            print("DEBUG: No active sub-tab found for image display.")
                            return
                    else:
                        # Fallback: try to use encode canvas if we're in image tab
                        canvas_to_use = self.encode_canvas
                        photo_storage_var_name = 'encode_photo'
                        max_width, max_height = 350, 250
                        print("DEBUG: Using fallback canvas for image display.")
                except Exception as e:
                    print(f"DEBUG: Error determining image sub-tab: {e}")
                    # Fallback: try to use encode canvas
                    canvas_to_use = self.encode_canvas
                    photo_storage_var_name = 'encode_photo'
                    max_width, max_height = 350, 250
            elif "Dispatch" in current_tab_text:
                canvas_to_use = self.email_canvas
                photo_storage_var_name = 'email_photo'
                max_width, max_height = 450, 450
            else:
                print("DEBUG: No active canvas found for image display.")
                return

            # Resize image to fit within canvas dimensions while maintaining aspect ratio
            # Calculate aspect ratio
            img_ratio = img.width / img.height
            canvas_ratio = max_width / max_height
            
            if img_ratio > canvas_ratio:
                # Image is wider than canvas, fit to width
                new_width = max_width
                new_height = int(max_width / img_ratio)
            else:
                # Image is taller than canvas, fit to height
                new_height = max_height
                new_width = int(max_height * img_ratio)
            
            img = img.resize((new_width, new_height), Image.LANCZOS)

            # Create PhotoImage. Crucially, pass `master=self.root` or assign to an instance attribute
            # to prevent it from being garbage-collected.
            photo = ImageTk.PhotoImage(img)

            # Store the PhotoImage reference in the class instance
            setattr(self, photo_storage_var_name, photo)
            # Also keep a general reference in a list, though the instance attribute is usually enough
            self.all_photo_images.append(photo)

            canvas_to_use.delete("all") # Clear previous image

            # Get current canvas dimensions for centering
            # Use winfo_width/height but fall back to max_width/height if not yet rendered
            canvas_width = canvas_to_use.winfo_width() if canvas_to_use.winfo_width() > 1 else max_width
            canvas_height = canvas_to_use.winfo_height() if canvas_to_use.winfo_height() > 1 else max_height
            
            # Update canvas size based on what was determined, if it changes things
            canvas_to_use.config(width=canvas_width, height=canvas_height)

            # Place the image in the center of the canvas
            canvas_to_use.create_image(
                canvas_width / 2,
                canvas_height / 2,
                anchor="center",
                image=getattr(self, photo_storage_var_name)
            )

            print(f"DEBUG: Displayed image on '{current_tab_text}' tab. Original size: {img.width}x{img.height}, Thumbnail size: {photo.width()}x{photo.height()}, Canvas size: {canvas_width}x{canvas_height}")

        except FileNotFoundError:
            self.root.after(0, lambda: messagebox.showerror("Error", "Image file not found."))
            print(f"ERROR: File not found for {path_or_image}")
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Image Display Error", f"Failed to display image: {e}"))
            print(f"ERROR: General error displaying image: {e}")
            if img:
                print(f"DEBUG: PIL Image details before error: Mode={img.mode}, Size={img.size}")


    def hide_message(self):
        """
        Hides a secret message within the loaded image using LSB steganography.
        This function should be called in a separate thread.
        """
        if not self.image_path:
            self.root.after(0, lambda: messagebox.showerror("Error", "Please load an image first."))
            return

        img = None
        try:
            img = Image.open(self.image_path)
            # Ensure image is always RGB for consistent LSB operations. Alpha channel (A) is dropped.
            if img.mode != 'RGB':
                print(f"DEBUG (hide_message): Converting image from {img.mode} to RGB.")
                img = img.convert('RGB')
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Image Load Error", f"Could not open original image for hiding: {e}"))
            return

        original_width, original_height = img.size
        # Flatten the image into a 1D array of pixel component values (R1, G1, B1, R2, G2, B2, ...)
        # Using .astype(np.uint8) is critical to ensure values wrap around 255 for bitwise operations.
        pixel_array_flat = np.array(img, dtype=np.uint8).flatten()

        msg = self.message_box.get("1.0", tk.END).strip()
        if not msg:
            self.root.after(0, lambda: messagebox.showwarning("Warning", "Please enter a message to hide."))
            return

        delimiter = "###END###"
        msg_with_delimiter = msg + delimiter
        
        # Convert message + delimiter to a full binary string
        bits_raw_message = ''.join(format(ord(c), '08b') for c in msg_with_delimiter)
        
        # Validate the binary string
        if not all(bit in '01' for bit in bits_raw_message):
            self.root.after(0, lambda: messagebox.showerror("Error", "Invalid characters in message. Please use only standard ASCII characters."))
            return

        password_val = self.password.get()
        # Encrypt the binary string of the message
        bits_to_hide = self.encrypt(bits_raw_message, password_val)

        n = self.num_bits.get() # Number of LSB bits to use per pixel component

        # Calculate maximum hideable bits based on image size and LSB depth
        # Each pixel component (R, G, B) can store 'n' bits.
        max_bits_hideable = len(pixel_array_flat) * n
        
        if len(bits_to_hide) > max_bits_hideable:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Message is too long. Max hideable bits: {max_bits_hideable}. Your message requires {len(bits_to_hide)} bits. Try a smaller message, a larger image, or more LSB bits (if quality allows)."))
            return

        # Create a bitmask to clear the 'n' LSBs
        # Example: if n=1, mask is 11111110 (0xFE). if n=2, mask is 11111100 (0xFC)
        mask_clear_lsb = (~((1 << n) - 1)) & 0xFF

        # --- Embedding Loop Logic ---
        # Iterate through the message bits, 'n' bits at a time
        # Correspondingly, iterate through the pixel components array.
        bits_embedded = 0
        for bit_offset in range(0, len(bits_to_hide), n):
            pixel_component_index = bit_offset // n
            
            # Ensure we do not go out of bounds of the image's pixel components
            if pixel_component_index >= len(pixel_array_flat):
                print(f"WARNING: Ran out of pixel capacity during embedding. Message truncated. Embedded {bit_offset} bits out of {len(bits_to_hide)}.")
                break

            # Get 'n' bits from the message's binary string (e.g., '101' if n=3)
            chunk = bits_to_hide[bit_offset : bit_offset + n]
            
            # If the last chunk is shorter than 'n', pad it with zeros.
            # E.g., if n=3 and last chunk is '10', it becomes '100'.
            if len(chunk) < n:
                chunk = chunk.ljust(n, '0')

            val_to_embed = int(chunk, 2) # Convert the binary chunk to an integer value

            # Get the current pixel component value, clear its 'n' LSBs using the mask,
            # then OR in the new 'val_to_embed' bits.
            current_pixel_value = pixel_array_flat[pixel_component_index]
            modified_pixel_value = (current_pixel_value & mask_clear_lsb) | val_to_embed
            pixel_array_flat[pixel_component_index] = modified_pixel_value
            bits_embedded += len(chunk)

        print(f"DEBUG (hide_message): Total bits to embed: {len(bits_to_hide)}. Bits actually embedded: {bits_embedded}. Pixel components used: {min(pixel_component_index + 1, len(pixel_array_flat))}")

        # Reshape the modified flattened array back to its original 3D RGB shape
        # Ensure the final array has the correct dimensions (height, width, 3 for RGB)
        new_pixel_array = pixel_array_flat.reshape(original_height, original_width, 3)
        self.processed_image = Image.fromarray(new_pixel_array, 'RGB')

        # Update image info and show success message on the main Tkinter thread
        self.root.after(0, lambda: self.image_info_label.config(text="✅ Message injected successfully!\n\nImage processed and ready to save.\n\nRemember to save as PNG for successful extraction!"))
        self.root.after(0, lambda: messagebox.showinfo("Success", "Message injected successfully. Remember to save as PNG for successful extraction!"))

    def save_image(self):
        """Saves the processed (steganographic) image to a file."""
        if not self.processed_image:
            messagebox.showwarning("Warning", "No processed image to save. Inject a message first.")
            return
        
        # Always default to PNG for reliable steganography
        path = filedialog.asksaveasfilename(defaultextension=".png", 
                                             filetypes=[("PNG Image", "*.png"),
                                                         ("Bitmap Image", "*.bmp"),
                                                         ("All Files", "*.*")])
        if path:
            file_extension = os.path.splitext(path)[1].lower()
            
            # Strongly recommend PNG format
            if file_extension not in ('.png', '.bmp'):
                confirm = messagebox.askyesno("Warning: Lossy Format",
                                             f"You are saving as {file_extension.upper()}. "
                                             "This is a lossy format and will likely destroy your hidden message. "
                                             "Are you sure you want to proceed? (PNG or BMP is recommended)",
                                             icon='warning')
                if not confirm:
                    print("DEBUG: User cancelled save due to lossy format warning.")
                    return # User chose not to save

            try:
                # Always save as PNG for best compatibility
                if file_extension != '.png':
                    # Convert path to PNG if user chose different format
                    png_path = os.path.splitext(path)[0] + '.png'
                    self.processed_image.save(png_path)
                    messagebox.showinfo("Saved", f"Image saved as PNG to {png_path}. This file contains your hidden message.")
                    print(f"DEBUG: Saved as PNG: {png_path}")
                else:
                    self.processed_image.save(path)
                    messagebox.showinfo("Saved", f"Image saved to {path}. This file contains your hidden message.")
                    print(f"DEBUG: Saved as PNG: {path}")
                    
            except Exception as e:
                messagebox.showerror("Save Error", f"Failed to save image: {e}\nEnsure filename is valid and disk has space.")
                print(f"ERROR: Failed to save image to {path}: {e}")

    def extract_message(self):
        """
        Extracts a hidden message from the loaded steganographic image.
        This function should be called in a separate thread.
        """
        if not self.image_path:
            self.root.after(0, lambda: messagebox.showerror("Error", "Please load an image first to extract a message."))
            return

        img = None
        try:
            img = Image.open(self.image_path).convert("RGB")
            # Ensure image is always RGB for consistent LSB extraction. Alpha channel (A) is dropped if present.
            if img.mode != 'RGB':
                print(f"DEBUG (extract_message): Converting image from {img.mode} to RGB.")
                img = img.convert('RGB')
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Image Load Error", f"Could not open image for extraction: {e}\nIs the file corrupted or not an image?"))
            return

        # Flatten the image into a 1D array of pixel component values
        # Ensure dtype=uint8 for correct bitwise operations.
        pixel_array_flat = np.array(img, dtype=np.uint8).flatten()

        n = self.num_bits.get() # LSB depth for extraction
        delimiter = "###END###" # Must match the delimiter used in hide_message()
        
        print(f"\n--- Extraction Debugging ---")
        print(f"DEBUG: Extraction LSB Depth (n): {n}")
        print(f"DEBUG: Delimiter: '{delimiter}'")
        print(f"DEBUG: Image pixel component count: {len(pixel_array_flat)}")

        extracted_raw_bits = ""
        # Create a mask to extract 'n' LSBs (e.g., n=1: 00000001; n=2: 00000011)
        mask_extract_lsb = (1 << n) - 1

        # Extract 'n' LSBs from each pixel component
        # Only extract enough bits to potentially contain the message
        max_bits_to_extract = min(len(pixel_array_flat) * n, 100000)  # Limit to prevent excessive processing
        bits_extracted = 0
        
        for idx, val in enumerate(pixel_array_flat):
            if bits_extracted >= max_bits_to_extract:
                break
                
            # Isolate 'n' LSBs using bitwise AND with the mask
            chunk = bin(val & mask_extract_lsb)[2:].zfill(n) # Convert to binary string, pad with zeros
            extracted_raw_bits += chunk
            bits_extracted += n
            
            # Optional: print first few extractions for sanity check
            if idx < 10: # Print for first 10 pixel components (approx. 3 RGB pixels)
                print(f"DEBUG: Pixel component {idx} (value {val}): Extracted LSBs '{chunk}'")

        print(f"DEBUG: Total extracted raw bits length: {len(extracted_raw_bits)}")
        print(f"DEBUG: First 200 raw bits: {extracted_raw_bits[:200]}")

        password_val = self.password.get()
        print(f"DEBUG: Decrypt Key (raw string from input): '{password_val}' (length: {len(password_val)})")

        # Decrypt the raw bits using the provided password
        decrypted_bits = self.encrypt(extracted_raw_bits, password_val)
        print(f"DEBUG: Total decrypted bits length: {len(decrypted_bits)}")
        print(f"DEBUG: First 200 decrypted bits: {decrypted_bits[:200]}")

        message_candidate = "" # Use a different name for the string we're building
        delimiter_found = False
        
        # Reconstruct message from decrypted bits, 8 bits (1 byte) at a time
        # Ensure we process the whole `decrypted_bits` string to find the delimiter.
        for i in range(0, len(decrypted_bits), 8):
            byte_segment = decrypted_bits[i:i+8]
            
            # Ensure we have a full 8-bit segment for conversion
            if len(byte_segment) < 8:
                print(f"DEBUG: Incomplete byte segment '{byte_segment}' at bit index {i}. Not enough bits for a full character. Stopping character conversion.")
                break

            try:
                char_code = int(byte_segment, 2)
                
                # Append character directly, regardless of printability.
                # This is critical for `endswith` check to be accurate against the raw embedded string.
                if 0 <= char_code <= 255:
                    message_candidate += chr(char_code)
                else:
                    # Should ideally not happen if bits are correctly formed from bytes
                    print(f"WARNING: Character code {char_code} out of 0-255 range for byte '{byte_segment}' at bit index {i}. Skipping character.")
                    continue # Skip this char, continue loop

                # Crucial: Check for delimiter *after* appending each character
                if message_candidate.endswith(delimiter):
                    # If found, remove the delimiter from the message
                    message = message_candidate[:-len(delimiter)]
                    delimiter_found = True
                    print(f"DEBUG: Delimiter '{delimiter}' found at character count {len(message_candidate)}. Actual message length: {len(message)}")
                    break # Stop extraction, message found!

            except ValueError:
                print(f"ERROR: ValueError during int(byte_segment, 2) for byte: '{byte_segment}' at bit index {i}. This means the bit string for a byte is invalid. Suggests severe data corruption or incorrect LSB depth/password. Stopping extraction.")
                break
            except OverflowError: # Catches if int() results in an excessively large number, very rare for byte conversions
                print(f"ERROR: OverflowError for char_code: {char_code}. Very unusual. Stopping extraction.")
                break
            except Exception as e:
                print(f"ERROR: Unexpected error during character reconstruction at bit index {i}: {e}. Stopping extraction.")
                break

        # Schedule GUI updates on the main Tkinter thread
        self.root.after(0, lambda: self.output_box.delete("1.0", tk.END))
        if delimiter_found and message.strip(): # Check message.strip() to avoid showing empty messages
            self.root.after(0, lambda: self.output_box.insert(tk.END, message))
            self.root.after(0, lambda: messagebox.showinfo("Extraction Success", "Message extracted successfully!"))
        else:
            final_output_text = ""
            if not delimiter_found:
                final_output_text += f"Delimiter '{delimiter}' was NOT found in the decrypted message.\nThis is the most common reason for failure.\n\n"
            final_output_text += "--- Troubleshooting Checklist ---\n"
            
            # Add a specific check based on the loaded image format
            loaded_file_extension = os.path.splitext(self.image_path)[1].lower() if self.image_path else ""
            if loaded_file_extension in ('.jpg', '.jpeg'):
                final_output_text += "1. **WARNING: Loaded a JPEG!** JPEG is a 'lossy' format and will almost certainly destroy hidden LSB data. **For reliable steganography, you MUST use PNG or BMP images only.**\n"
            else:
                final_output_text += "1. **Image Format Check:** Ensure the image loaded for extraction was saved as a **PNG or BMP** after injection. Other formats (like JPG) are 'lossy' and corrupt hidden data.\n"

            final_output_text += "2. **LSB Depth Mismatch:** 'LSB Depth' used during EXTRACTION MUST EXACTLY MATCH 'LSB Bits' used during INJECTION.\n"
            final_output_text += "3. **Password Mismatch:** 'Decrypt Key' (password) used during EXTRACTION MUST EXACTLY MATCH the password used during INJECTION (or both blank).\n"
            final_output_text += "4. **Wrong Image:** Are you trying to extract from the **ORIGINAL image**, not the stego-image (the one you saved after injecting)?\n"
            final_output_text += "5. **Message Too Long:** The message + delimiter might be too long for the image's capacity at the given LSB depth, causing truncation or incomplete embedding.\n"
            final_output_text += "\n--- Quick Fix Steps ---\n"
            final_output_text += "1. Go to INJECT tab and load a PNG image\n"
            final_output_text += "2. Enter a simple message like 'Hello'\n"
            final_output_text += "3. Set LSB depth = 1, password = 'test123'\n"
            final_output_text += "4. Click Inject, then Save Clone as PNG\n"
            final_output_text += "5. Come back to EXTRACT tab and load the saved PNG\n"
            final_output_text += "6. Use same LSB depth = 1, password = 'test123'\n"
            final_output_text += "7. Click Decode Intel\n"
            final_output_text += "\n--- Raw Decrypted Characters for Advanced Debugging (may contain unprintable chars like '\\x00') ---\n"
            final_output_text += f"Attempted message (full string built before delimiter check):\n'{message_candidate}'\n" 
            final_output_text += f"Length of attempted message: {len(message_candidate)} characters.\n"
            final_output_text += f"Delimiter length: {len(delimiter)} characters.\n"
            
            # Add more detailed debugging info
            final_output_text += f"\n--- Detailed Debug Info ---\n"
            final_output_text += f"LSB Depth used: {n}\n"
            final_output_text += f"Password used: '{password_val}'\n"
            final_output_text += f"Image file: {os.path.basename(self.image_path) if self.image_path else 'None'}\n"
            final_output_text += f"Image format: {loaded_file_extension}\n"
            
            final_output_text += "\n--- Raw Extracted & Decrypted Bits Snippets (First 512 bits) ---\n"
            final_output_text += f"Extracted raw bits: {extracted_raw_bits[:512]}\n"
            final_output_text += f"Decrypted bits:     {decrypted_bits[:512]}\n"

            self.root.after(0, lambda: self.output_box.insert(tk.END, final_output_text))
            self.root.after(0, lambda: messagebox.showwarning("Extraction Failed", "Could not extract a readable message. See output box for detailed troubleshooting."))
        print(f"--- Extraction Debugging End ---\n")

    def test_steganography(self):
        """
        Test function to verify steganography functionality.
        This helps debug issues with the extraction process.
        """
        test_message = "Hello World"
        test_password = "test123"
        delimiter = "###END###"
        
        print("\n--- Steganography Test ---")
        print(f"Test message: '{test_message}'")
        print(f"Test password: '{test_password}'")
        print(f"Delimiter: '{delimiter}'")
        
        # Test encryption/decryption
        msg_with_delimiter = test_message + delimiter
        bits_raw_message = ''.join(format(ord(c), '08b') for c in msg_with_delimiter)
        print(f"Original bits: {bits_raw_message[:100]}...")
        
        encrypted_bits = self.encrypt(bits_raw_message, test_password)
        print(f"Encrypted bits: {encrypted_bits[:100]}...")
        
        decrypted_bits = self.encrypt(encrypted_bits, test_password)
        print(f"Decrypted bits: {decrypted_bits[:100]}...")
        
        # Test message reconstruction
        reconstructed_message = ""
        for i in range(0, len(decrypted_bits), 8):
            byte_segment = decrypted_bits[i:i+8]
            if len(byte_segment) == 8:
                char_code = int(byte_segment, 2)
                if 0 <= char_code <= 255:
                    reconstructed_message += chr(char_code)
                    if reconstructed_message.endswith(delimiter):
                        final_message = reconstructed_message[:-len(delimiter)]
                        print(f"Reconstructed message: '{final_message}'")
                        print(f"Test PASSED: {final_message == test_message}")
                        break
        
        print("--- End Test ---\n")

    def hide_message_in_audio(self):
        """
        Hides a secret message within an audio file using LSB steganography.
        This function should be called in a separate thread.
        """
        if not hasattr(self, 'audio_path') or not self.audio_path:
            self.root.after(0, lambda: messagebox.showerror("Error", "Please load an audio file first."))
            return

        try:
            # Open the audio file
            with wave.open(self.audio_path, 'rb') as audio_file:
                # Get audio parameters
                frames = audio_file.getnframes()
                sample_rate = audio_file.getframerate()
                channels = audio_file.getnchannels()
                sample_width = audio_file.getsampwidth()
                
                # Read all audio data
                audio_data = audio_file.readframes(frames)
                
            # Convert to numpy array
            if sample_width == 2:  # 16-bit
                audio_array = np.frombuffer(audio_data, dtype=np.int16)
                # Convert to uint16 for easier bit manipulation
                audio_array = audio_array.astype(np.uint16)
            elif sample_width == 4:  # 32-bit
                audio_array = np.frombuffer(audio_data, dtype=np.int32)
            else:  # 8-bit
                audio_array = np.frombuffer(audio_data, dtype=np.uint8)
            
            # Get message to hide
            msg = self.audio_message_box.get("1.0", tk.END).strip()
            if not msg:
                self.root.after(0, lambda: messagebox.showwarning("Warning", "Please enter a message to hide."))
                return

            delimiter = "###END###"
            msg_with_delimiter = msg + delimiter
            
            # Convert message to binary
            bits_raw_message = ''.join(format(ord(c), '08b') for c in msg_with_delimiter)
            
            # Validate the binary string
            if not all(bit in '01' for bit in bits_raw_message):
                self.root.after(0, lambda: messagebox.showerror("Error", "Invalid characters in message. Please use only standard ASCII characters."))
                return

            password_val = self.audio_password.get()
            # Encrypt the binary string
            bits_to_hide = self.encrypt(bits_raw_message, password_val)

            n = self.audio_num_bits.get() # Number of LSB bits to use per sample
            
            # Check capacity
            max_bits_hideable = len(audio_array) * n
            if len(bits_to_hide) > max_bits_hideable:
                self.root.after(0, lambda: messagebox.showerror("Error", 
                    f"Message is too long. Max hideable bits: {max_bits_hideable}. Your message requires {len(bits_to_hide)} bits. Try a shorter message or more LSB bits."))
                return

            # Create a copy of the audio array
            stego_audio = audio_array.copy()
            
            # Create mask to clear LSBs
            mask_clear_lsb = (~((1 << n) - 1))
            if sample_width == 2:  # 16-bit
                mask_clear_lsb &= 0xFFFF
            elif sample_width == 4:  # 32-bit
                mask_clear_lsb &= 0xFFFFFFFF
            else:  # 8-bit
                mask_clear_lsb &= 0xFF

            # Embed bits
            bits_embedded = 0
            for bit_offset in range(0, len(bits_to_hide), n):
                sample_index = bit_offset // n
                
                if sample_index >= len(stego_audio):
                    break
                
                chunk = bits_to_hide[bit_offset : bit_offset + n]
                if len(chunk) < n:
                    chunk = chunk.ljust(n, '0')
                
                val_to_embed = int(chunk, 2)
                current_sample = stego_audio[sample_index]
                modified_sample = (current_sample & mask_clear_lsb) | val_to_embed
                stego_audio[sample_index] = modified_sample
                bits_embedded += len(chunk)

            # Save the stego audio
            output_path = filedialog.asksaveasfilename(defaultextension=".wav",
                                                      filetypes=[("WAV Audio", "*.wav"),
                                                                ("All Files", "*.*")])
            if output_path:
                with wave.open(output_path, 'wb') as output_file:
                    output_file.setnchannels(channels)
                    output_file.setsampwidth(sample_width)
                    output_file.setframerate(sample_rate)
                    
                    # Convert back to bytes
                    if sample_width == 2:  # 16-bit
                        output_data = stego_audio.astype(np.int16).tobytes()
                    elif sample_width == 4:  # 32-bit
                        output_data = stego_audio.astype(np.int32).tobytes()
                    else:  # 8-bit
                        output_data = stego_audio.astype(np.uint8).tobytes()
                    
                    output_file.writeframes(output_data)
                
                self.processed_audio_path = output_path
                self.root.after(0, lambda: messagebox.showinfo("Success", 
                    f"Message injected successfully! Audio saved to {output_path}"))
                print(f"DEBUG: Audio steganography completed. Bits embedded: {bits_embedded}")
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to hide message in audio: {e}"))
            print(f"ERROR: Audio steganography failed: {e}")

    def extract_message_from_audio(self):
        """
        Extracts a hidden message from an audio file.
        This function should be called in a separate thread.
        """
        if not hasattr(self, 'audio_path') or not self.audio_path:
            self.root.after(0, lambda: messagebox.showerror("Error", "Please load an audio file first."))
            return

        try:
            # Open the audio file
            with wave.open(self.audio_path, 'rb') as audio_file:
                # Get audio parameters
                frames = audio_file.getnframes()
                sample_rate = audio_file.getframerate()
                channels = audio_file.getnchannels()
                sample_width = audio_file.getsampwidth()
                
                # Read all audio data
                audio_data = audio_file.readframes(frames)
                
            # Convert to numpy array
            if sample_width == 2:  # 16-bit
                audio_array = np.frombuffer(audio_data, dtype=np.int16)
                # Convert to uint16 for easier bit manipulation
                audio_array = audio_array.astype(np.uint16)
            elif sample_width == 4:  # 32-bit
                audio_array = np.frombuffer(audio_data, dtype=np.int32)
            else:  # 8-bit
                audio_array = np.frombuffer(audio_data, dtype=np.uint8)
            
            n = self.audio_num_bits.get() # LSB depth for extraction
            delimiter = "###END###"
            
            print(f"\n--- Audio Extraction Debugging ---")
            print(f"DEBUG: Audio LSB Depth (n): {n}")
            print(f"DEBUG: Audio samples count: {len(audio_array)}")
            print(f"DEBUG: Sample width: {sample_width} bytes")

            # Extract bits
            extracted_raw_bits = ""
            mask_extract_lsb = (1 << n) - 1
            
            max_bits_to_extract = min(len(audio_array) * n, 100000)
            bits_extracted = 0
            
            for idx, sample in enumerate(audio_array):
                if bits_extracted >= max_bits_to_extract:
                    break
                
                chunk = bin(sample & mask_extract_lsb)[2:].zfill(n)
                extracted_raw_bits += chunk
                bits_extracted += n
                
                if idx < 10:  # Show first few extractions
                    print(f"DEBUG: Sample {idx} (value {sample}): Extracted LSBs '{chunk}'")

            print(f"DEBUG: Total extracted raw bits length: {len(extracted_raw_bits)}")
            print(f"DEBUG: First 200 raw bits: {extracted_raw_bits[:200]}")

            password_val = self.audio_password.get()
            print(f"DEBUG: Audio Decrypt Key: '{password_val}' (length: {len(password_val)})")

            # Decrypt the raw bits
            decrypted_bits = self.encrypt(extracted_raw_bits, password_val)
            print(f"DEBUG: Total decrypted bits length: {len(decrypted_bits)}")
            print(f"DEBUG: First 200 decrypted bits: {decrypted_bits[:200]}")

            # Reconstruct message
            message_candidate = ""
            delimiter_found = False
            
            for i in range(0, len(decrypted_bits), 8):
                byte_segment = decrypted_bits[i:i+8]
                
                if len(byte_segment) < 8:
                    print(f"DEBUG: Incomplete byte segment '{byte_segment}' at bit index {i}")
                    break
                
                try:
                    char_code = int(byte_segment, 2)
                    if 0 <= char_code <= 255:
                        message_candidate += chr(char_code)
                        
                        if message_candidate.endswith(delimiter):
                            message = message_candidate[:-len(delimiter)]
                            delimiter_found = True
                            print(f"DEBUG: Delimiter found! Message: '{message}'")
                            break
                            
                except ValueError as e:
                    print(f"ERROR: ValueError during byte conversion: {e}")
                    break

            # Update GUI
            self.root.after(0, lambda: self.audio_output_box.delete("1.0", tk.END))
            if delimiter_found and message.strip():
                self.root.after(0, lambda: self.audio_output_box.insert(tk.END, message))
                self.root.after(0, lambda: messagebox.showinfo("Extraction Success", "Message extracted successfully from audio!"))
            else:
                error_text = f"Failed to extract message from audio.\n\n"
                error_text += "--- Troubleshooting ---\n"
                error_text += "1. Check if the audio file contains hidden data\n"
                error_text += "2. Verify LSB depth matches the injection\n"
                error_text += "3. Verify password matches exactly\n"
                error_text += "4. Ensure audio format is WAV\n"
                error_text += f"\nAttempted message: '{message_candidate}'\n"
                error_text += f"Message length: {len(message_candidate)} characters\n"
                
                self.root.after(0, lambda: self.audio_output_box.insert(tk.END, error_text))
                self.root.after(0, lambda: messagebox.showwarning("Extraction Failed", "Could not extract message from audio."))
            
            print(f"--- Audio Extraction Debugging End ---\n")
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Failed to extract message from audio: {e}"))
            print(f"ERROR: Audio extraction failed: {e}")

    def load_audio_gui(self):
        """
        Opens a file dialog to load an audio file.
        This function is designed to be run in a separate thread.
        """
        file_path = filedialog.askopenfilename(filetypes=[("WAV Audio", "*.wav"),
                                                          ("All Audio", "*.wav *.mp3 *.flac"),
                                                          ("All Files", "*.*")])
        if file_path:
            self.audio_path = file_path
            print(f"DEBUG: Loaded audio path: {self.audio_path}")
            
            # Check file format
            if not file_path.lower().endswith('.wav'):
                self.root.after(0, lambda: messagebox.showwarning("Audio Format Warning",
                                                                "For best results, use WAV format. Other formats may not work reliably."))
            
            # Get audio info for display
            try:
                with wave.open(file_path, 'rb') as audio_file:
                    frames = audio_file.getnframes()
                    sample_rate = audio_file.getframerate()
                    channels = audio_file.getnchannels()
                    sample_width = audio_file.getsampwidth()
                    duration = frames / sample_rate
                    
                    info_text = f"Audio File: {os.path.basename(file_path)}\n"
                    info_text += f"Duration: {duration:.2f} seconds\n"
                    info_text += f"Sample Rate: {sample_rate} Hz\n"
                    info_text += f"Channels: {channels}\n"
                    info_text += f"Bit Depth: {sample_width * 8}-bit\n"
                    info_text += f"Total Samples: {frames:,}"
                    
                    self.root.after(0, lambda: self.audio_info_label.config(text=info_text))
                    self.root.after(0, lambda: self.audio_extract_info_label.config(text=info_text))
                    self.root.after(0, lambda: self.audio_preview_label.config(text=info_text))
                    self.root.after(0, lambda: self.audio_extract_preview_label.config(text=info_text))
                    
                    # Draw a simple waveform on the canvases
                    self.root.after(0, lambda: self.draw_audio_waveform(self.audio_inject_canvas, duration))
                    self.root.after(0, lambda: self.draw_audio_waveform(self.audio_extract_canvas, duration))
                    
            except Exception as e:
                error_text = f"Error reading audio file: {e}"
                self.root.after(0, lambda: self.audio_info_label.config(text=error_text))
                self.root.after(0, lambda: self.audio_extract_info_label.config(text=error_text))
                self.root.after(0, lambda: self.audio_preview_label.config(text=error_text))
                self.root.after(0, lambda: self.audio_extract_preview_label.config(text=error_text))
                print(f"ERROR: Failed to read audio file info: {e}")
        else:
            print("DEBUG: Audio loading cancelled by user.")

    def load_video_gui(self):
        """
        Opens a file dialog to load a video and then updates info labels.
        This function is designed to be run in a separate thread.
        """
        file_path = filedialog.askopenfilename(filetypes=[("Video Files", "*.mp4 *.avi *.mov *.mkv *.wmv")])
        if file_path:
            self.video_path = file_path
            print(f"DEBUG: Loaded video path: {self.video_path}")
            
            # Get video info for display
            try:
                file_size = os.path.getsize(file_path) / (1024 * 1024)  # MB
                
                info_text = f"Video File: {os.path.basename(file_path)}\n"
                info_text += f"File Size: {file_size:.1f} MB\n"
                info_text += f"Path: {os.path.dirname(file_path)}"
                
                # Update both inject and extract info labels
                self.root.after(0, lambda: self.video_info_label.config(text=info_text))
                self.root.after(0, lambda: self.video_extract_info_label.config(text=info_text))
                
                # Update preview labels
                self.root.after(0, lambda: self.video_preview_label.config(text=f"Video loaded: {os.path.basename(file_path)}"))
                self.root.after(0, lambda: self.video_extract_preview_label.config(text=f"Video loaded: {os.path.basename(file_path)}"))
                
                # Draw video preview on canvases
                self.root.after(0, lambda: self.draw_video_preview(self.video_inject_canvas))
                self.root.after(0, lambda: self.draw_video_preview(self.video_extract_canvas))
                
            except Exception as e:
                error_text = f"Error reading video file: {e}"
                self.root.after(0, lambda: self.video_info_label.config(text=error_text))
                self.root.after(0, lambda: self.video_extract_info_label.config(text=error_text))
                print(f"ERROR: Failed to read video file info: {e}")
        else:
            print("DEBUG: Video loading cancelled by user.")

    def draw_video_preview(self, canvas):
        """Draws a video preview placeholder on the canvas."""
        canvas.delete("all")
        
        # Get canvas dimensions
        width = canvas.winfo_width() if canvas.winfo_width() > 1 else 400
        height = canvas.winfo_height() if canvas.winfo_height() > 1 else 200
        
        # Draw a video frame representation
        center_x, center_y = width // 2, height // 2
        
        # Draw a video frame border
        frame_width, frame_height = width - 40, height - 40
        canvas.create_rectangle(20, 20, width - 20, height - 20, 
                              outline="#00FF9F", width=2, fill="#000000")
        
        # Draw play button triangle
        triangle_size = 30
        canvas.create_polygon(center_x - triangle_size//2, center_y - triangle_size,
                            center_x - triangle_size//2, center_y + triangle_size,
                            center_x + triangle_size, center_y,
                            fill="#00FF9F", outline="#00FF9F")
        
        # Add text
        canvas.create_text(center_x, height - 30, text="🎬 Video Preview", 
                         fill="#00FF9F", font=("Consolas", 12, "bold"))
        canvas.create_text(center_x, height - 10, text="Load video file to see preview", 
                         fill="#8a2be2", font=("Consolas", 8))

    def hide_message_in_video(self):
        """Hides a message in video using LSB steganography."""
        if not self.video_path:
            messagebox.showerror("Error", "Please load a video first!")
            return
        
        message = self.video_message_box.get("1.0", tk.END).strip()
        if not message:
            messagebox.showerror("Error", "Please enter a message to hide!")
            return
        
        try:
            # Convert message to binary
            message_bits = ''.join(format(ord(char), '08b') for char in message)
            # Add delimiter as binary
            delimiter_bits = ''.join(format(ord(char), '08b') for char in '###END###')
            message_bits += delimiter_bits
            
            # Get LSB depth
            n = int(self.video_num_bits.get())
            password = self.video_password.get()
            
            # Encrypt the message bits
            encrypted_bits = self.encrypt(message_bits, password)
            
            # Open video
            cap = cv2.VideoCapture(self.video_path)
            if not cap.isOpened():
                messagebox.showerror("Error", "Could not open video file!")
                return
            
            # Get video properties
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            # Check if video has enough capacity
            total_pixels = width * height * total_frames * 3  # 3 color channels
            required_pixels = len(encrypted_bits) // n
            
            if required_pixels > total_pixels:
                messagebox.showerror("Error", f"Video too small! Need {required_pixels} pixels, have {total_pixels}")
                cap.release()
                return
            
            # Create output video writer
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            output_path = self.video_path.replace('.', '_steganographed.')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
            
            # Process frames
            frame_count = 0
            bit_index = 0
            
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Convert frame to numpy array
                frame_array = np.array(frame)
                
                # Hide message in this frame if there are bits left
                if bit_index < len(encrypted_bits):
                    frame_array = self._hide_bits_in_frame(frame_array, encrypted_bits, bit_index, n)
                    bit_index += width * height * 3 * n
                
                # Write frame
                out.write(frame_array)
                frame_count += 1
                
                # Update progress
                if frame_count % 10 == 0:
                    progress = (frame_count / total_frames) * 100
                    self.video_info_label.config(text=f"Processing: {progress:.1f}%")
                    self.root.update()
            
            # Clean up
            cap.release()
            out.release()
            
            # Save the processed video path
            self.processed_video_path = output_path
            
            # Update info
            self.video_info_label.config(text=f"Message hidden successfully!\nSaved as: {os.path.basename(output_path)}")
            messagebox.showinfo("Success", f"Message hidden in video!\nSaved as: {os.path.basename(output_path)}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to hide message in video: {e}")
            print(f"ERROR: Video steganography failed: {e}")

    def _hide_bits_in_frame(self, frame, bits, start_bit, n):
        """Hides bits in a video frame using LSB method."""
        height, width, channels = frame.shape
        bit_index = start_bit
        
        for y in range(height):
            for x in range(width):
                for c in range(channels):
                    if bit_index >= len(bits):
                        return frame
                    
                    # Get n bits to hide
                    if bit_index + n <= len(bits):
                        bits_to_hide = bits[bit_index:bit_index + n]
                    else:
                        bits_to_hide = bits[bit_index:] + '0' * (n - len(bits[bit_index:]))
                    
                    # Ensure we only have valid binary digits
                    if not all(bit in '01' for bit in bits_to_hide):
                        continue
                    
                    # Convert bits to integer
                    try:
                        bits_int = int(bits_to_hide, 2)
                    except ValueError:
                        continue
                    
                    # Clear the n least significant bits
                    frame[y, x, c] = (frame[y, x, c] >> n) << n
                    
                    # Set the n least significant bits
                    frame[y, x, c] |= bits_int
                    
                    bit_index += n
        
        return frame

    def extract_message_from_video(self):
        """Extracts a hidden message from video using LSB steganography."""
        if not self.video_path:
            messagebox.showerror("Error", "Please load a video first!")
            return
        
        try:
            # Get parameters
            n = int(self.video_num_bits.get())
            password = self.video_password.get()
            
            # Open video
            cap = cv2.VideoCapture(self.video_path)
            if not cap.isOpened():
                messagebox.showerror("Error", "Could not open video file!")
                return
            
            # Get video properties
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            # Extract bits from frames
            extracted_bits = ""
            frame_count = 0
            max_bits_to_extract = 100000  # Limit to prevent infinite extraction
            
            while frame_count < total_frames and len(extracted_bits) < max_bits_to_extract:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Extract bits from this frame
                frame_bits = self._extract_bits_from_frame(frame, n)
                extracted_bits += frame_bits
                
                frame_count += 1
                
                # Update progress
                if frame_count % 10 == 0:
                    progress = (frame_count / total_frames) * 100
                    self.video_extract_info_label.config(text=f"Extracting: {progress:.1f}%")
                    self.root.update()
                
                # Check for delimiter (convert to binary first)
                delimiter_bits = ''.join(format(ord(char), '08b') for char in '###END###')
                if delimiter_bits in extracted_bits:
                    break
            
            cap.release()
            
            if delimiter_bits not in extracted_bits:
                messagebox.showerror("Error", "No hidden message found in video!")
                return
            
            # Split at delimiter and get the message bits
            message_bits = extracted_bits.split(delimiter_bits)[0]
            
            # Decrypt the message
            decrypted_bits = self.encrypt(message_bits, password)  # XOR is symmetric
            
            # Convert bits back to text
            message = ""
            for i in range(0, len(decrypted_bits), 8):
                if i + 8 <= len(decrypted_bits):
                    char_bits = decrypted_bits[i:i+8]
                    try:
                        char = chr(int(char_bits, 2))
                        message += char
                    except ValueError:
                        break
            
            # Display the extracted message
            self.video_output_box.delete("1.0", tk.END)
            self.video_output_box.insert("1.0", message)
            
            # Update info
            self.video_extract_info_label.config(text=f"Message extracted successfully!\nLength: {len(message)} characters")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to extract message from video: {e}")
            print(f"ERROR: Video extraction failed: {e}")

    def _extract_bits_from_frame(self, frame, n):
        """Extracts bits from a video frame using LSB method."""
        height, width, channels = frame.shape
        extracted_bits = ""
        
        for y in range(height):
            for x in range(width):
                for c in range(channels):
                    # Get the n least significant bits
                    pixel_value = frame[y, x, c]
                    bits = format(pixel_value & ((1 << n) - 1), f'0{n}b')
                    extracted_bits += bits
        
        return extracted_bits

    def save_video(self):
        """Saves the processed video with hidden message."""
        if not self.processed_video_path:
            messagebox.showerror("Error", "No processed video to save! Please inject a message first.")
            return
        
        try:
            # Ask user for save location
            save_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")],
                title="Save Video With Hidden Message"
            )
            
            if save_path:
                # Copy the processed video to the new location
                import shutil
                shutil.copy2(self.processed_video_path, save_path)
                
                messagebox.showinfo("Success", f"Video saved successfully!\nLocation: {save_path}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save video: {e}")
            print(f"ERROR: Video save failed: {e}")

    def show_workflow_guide(self):
        """Shows a workflow guide to help users understand the correct process."""
        guide_text = """
🔐 SHADOW-X WORKFLOW GUIDE

✅ CORRECT PROCESS:

📸 IMAGE STEGANOGRAPHY:
1. INJECT TAB:
   - Load PNG/BMP image (NOT JPEG)
   - Enter your secret message
   - Set LSB depth (1-4, recommend 1)
   - Enter password (optional)
   - Click "Inject"
   - Click "Save Clone" → Save as PNG

2. EXTRACT TAB:
   - Load the SAVED PNG file (not original)
   - Set SAME LSB depth as injection
   - Enter SAME password as injection
   - Click "Decode Intel"

🎧 AUDIO STEGANOGRAPHY:
1. AUDIO TAB → Inject Audio:
   - Load WAV audio file
   - Enter your secret message
   - Set LSB depth (1-4, recommend 1)
   - Enter password (optional)
   - Click "Inject Audio" → Save as WAV

2. AUDIO TAB → Extract Audio:
   - Load the SAVED WAV file (not original)
   - Set SAME LSB depth as injection
   - Enter SAME password as injection
   - Click "Extract Audio"

❌ COMMON MISTAKES:
- Using JPEG images (lossy format)
- Using MP3 audio (lossy format)
- Extracting from original file
- Different LSB depth between inject/extract
- Different password between inject/extract
- Not saving the processed file

💡 TIPS:
- Always use PNG for images, WAV for audio
- Test with simple message first
- Use LSB depth = 1 for best results
- Keep passwords simple (no special chars)
- Save processed files with clear names

🧪 TESTING:
- Use "Test Steg" button to verify functionality
- Start with short messages like "Hello"
- Use simple passwords like "test123"
        """
        
        # Create a new window for the guide
        guide_window = tk.Toplevel(self.root)
        guide_window.title("Shadow-X Workflow Guide")
        guide_window.geometry("600x500")
        guide_window.configure(bg="#0f0f0f")
        
        # Center the window
        guide_window.update_idletasks()
        x = guide_window.winfo_screenwidth() // 2 - guide_window.winfo_width() // 2
        y = guide_window.winfo_screenheight() // 2 - guide_window.winfo_height() // 2
        guide_window.geometry(f"+{x}+{y}")
        
        # Add the guide text
        text_widget = tk.Text(guide_window, bg="#1a1a1a", fg="#00FF9F", 
                             font=("Consolas", 10), wrap="word", padx=10, pady=10)
        text_widget.pack(fill="both", expand=True, padx=10, pady=10)
        text_widget.insert("1.0", guide_text)
        text_widget.config(state="disabled")  # Make read-only
        
        # Add close button
        tk.Button(guide_window, text="Close", command=guide_window.destroy,
                  bg="#FF3131", fg="white", font=("Consolas", 10, "bold")).pack(pady=10)

    def encrypt(self, bits_string, password):
        """
        Performs a symmetric XOR operation on a binary string using a password.
        Used for both encryption (bits -> encrypted_bits) and decryption (encrypted_bits -> bits).
        The password is converted to a repeating bit stream.
        """
        # Ensure password is treated as an empty string if None or non-string
        password = str(password).strip() if password is not None else ""

        if not password:
            print("DEBUG (encrypt/decrypt): No password provided or password is empty. Returning bits as is.")
            return bits_string

        # Convert password characters to 8-bit binary representation
        pwd_bits = ''.join(format(ord(c), '08b') for c in password)
        if not pwd_bits:
            # This case implies the password string was non-empty but consisted of chars that resulted in no binary (unlikely for normal chars)
            print("DEBUG (encrypt/decrypt): Password conversion to bits resulted in empty string. Returning bits as is.")
            return bits_string

        processed_bits_list = []
        len_pwd_bits = len(pwd_bits)
        
        # Validate that bits_string contains only '0' and '1' characters
        if not all(bit in '01' for bit in bits_string):
            print("WARNING (encrypt/decrypt): bits_string contains non-binary characters. This may cause issues.")
        
        for i, b in enumerate(bits_string):
            # XOR current message bit with corresponding password bit (using modulo for repetition)
            # Ensure 'b' and pwd_bits[i % len_pwd_bits] are indeed '0' or '1' strings before converting to int
            try:
                if b not in '01':
                    print(f"WARNING (encrypt/decrypt): Non-binary character encountered: b='{b}'. Skipping XOR for this bit.")
                    processed_bits_list.append('0')  # Default to 0 for invalid bits
                    continue
                    
                pwd_bit = pwd_bits[i % len_pwd_bits]
                if pwd_bit not in '01':
                    print(f"WARNING (encrypt/decrypt): Non-binary password bit encountered: pwd_bit='{pwd_bit}'. Skipping XOR for this bit.")
                    processed_bits_list.append(b)  # Keep original bit
                    continue
                    
                xor_result = str(int(b) ^ int(pwd_bit))
                processed_bits_list.append(xor_result)
            except (ValueError, IndexError) as e:
                # This should ideally not happen if bits_string and pwd_bits are truly '0' or '1'
                print(f"WARNING (encrypt/decrypt): Error during XOR operation: {e}. Skipping XOR for this bit.")
                processed_bits_list.append('0') # Default to 0 or original bit, depending on desired error handling
        return ''.join(processed_bits_list)

    def send_email(self):
        """
        Sends an email with the (steganographic) image attached.
        Requires sender email, password, and receiver email.
        This function should be called in a separate thread.
        """
        image_to_attach_path = self.image_path
        temp_path = None
        # If an image has been processed, save it temporarily for attachment
        if self.processed_image:
            # Use a more unique temp file name to prevent conflicts
            temp_path = "temp_stego_image_for_email_" + os.urandom(4).hex() + ".png"
            try:
                self.processed_image.save(temp_path)
                image_to_attach_path = temp_path
                print(f"DEBUG: Saved temporary stego image for email: {temp_path}")
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Email Error", f"Failed to save processed image temporarily for email: {e}"))
                print(f"ERROR: Failed to save temp image: {e}")
                return

        # If no image path is available (neither loaded nor processed), abort
        if not image_to_attach_path or not os.path.exists(image_to_attach_path):
            self.root.after(0, lambda: messagebox.showerror("Email Error", "No image available to attach. Load an image or inject a message first."))
            if self.processed_image and temp_path and os.path.exists(temp_path):
                os.remove(temp_path) # Clean up temp file if exists and we can't attach
                print(f"DEBUG: Cleaned up temp file due to no image path for attachment.")
            return

        sender = self.sender_email_entry.get().strip()
        s_password = self.sender_password_entry.get().strip()
        receiver = self.receiver_email_entry.get().strip()
        subject = self.email_subject_entry.get().strip()

        print(f"DEBUG (Email Validation): Sender: '{sender}'")
        print(f"DEBUG (Email Validation): Receiver: '{receiver}'")
        print(f"DEBUG (Email Validation): Subject: '{subject}'")

        if not sender or not s_password or not receiver:
            self.root.after(0, lambda: messagebox.showwarning("Warning", "Please fill in Sender Email, Password, and Target Email."))
            if self.processed_image and temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
            return

        msg_email = MIMEMultipart()
        msg_email['From'] = sender
        msg_email['To'] = receiver
        msg_email['Subject'] = subject
        msg_email.attach(MIMEText("This image contains a hidden payload. (Shadow-X Dispatch)", 'plain'))

        # Attach image to email
        try:
            with open(image_to_attach_path, 'rb') as fp:
                img_data = fp.read()
            image_mime = MIMEImage(img_data, name=os.path.basename(image_to_attach_path))
            msg_email.attach(image_mime)
            print(f"DEBUG: Attached image: {os.path.basename(image_to_attach_path)}")
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Email Error", f"Failed to attach image: {e}"))
            print(f"ERROR: Failed to attach image {image_to_attach_path}: {e}")
            if self.processed_image and temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
            return

        # Send email via SMTP
        try:
            context = ssl.create_default_context()
            smtp_server = "smtp.gmail.com" # Common for Gmail
            smtp_port = 587 # Standard for TLS/STARTTLS

            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls(context=context) # Secure the connection
                server.login(sender, s_password) # Login to SMTP server
                server.send_message(msg_email) # Send the email
            self.root.after(0, lambda: messagebox.showinfo("Success", f"Email sent to {receiver}"))
        except smtplib.SMTPAuthenticationError:
            self.root.after(0, lambda: messagebox.showerror("Email Failed", "Authentication failed. Check your email and password. For Gmail, you might need to use an 'App Password' if 2-Factor Authentication is enabled (disable 'Less secure app access' first)."))
        except smtplib.SMTPServerDisconnected as e:
            self.root.after(0, lambda: messagebox.showerror("Email Failed", f"SMTP Server Disconnected: {e}. Check internet connection or server address/port."))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Email Failed", f"An unexpected error occurred during email dispatch: {str(e)}\n\nCommon issues: Incorrect email/password, firewall blocking, incorrect SMTP server/port, or provider security settings."))
            print(f"ERROR: Email send failed: {e}")
        finally:
            # Always clean up the temporary image file
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
                print(f"DEBUG: Cleaned up temporary file: {temp_path}")


# --- Main Application Launch Point ---
def main():
    """Initializes and runs the Tkinter application."""
    initial_root = tk.Tk()
    initial_root.withdraw() # Hide the initial root window immediately

    def launch_shadow_x_app(parent_root):
        """Callback to launch ShadowXApp from MainSelectionScreen."""
        return ShadowXApp(parent_root)

    def open_project_info_in_browser_callback():
        """Callback to open project info HTML from MainSelectionScreen."""
        try:
            webbrowser.open(os.path.abspath(PROJECT_INFO_FILE))
        except Exception as e:
            messagebox.showerror("Error", f"Could not open project info: {e}")

    def launch_main_selection_screen_callback(parent_root):
        """Launches MainSelectionScreen after LoginWindow."""
        MainSelectionScreen(parent_root,
                            launch_shadow_x_app,
                            launch_shadow_x_app,  # Audio uses same app but different tab
                            launch_shadow_x_app,  # Video uses same app but different tab
                            open_project_info_in_browser_callback)

    def launch_login_window_callback(parent_root):
        """Launches LoginWindow after SplashScreen."""
        LoginWindow(parent_root, launch_main_selection_screen_callback)

    # Start the splash screen, which then chains to Login, then Main Selection, then ShadowXApp
    SplashScreen(initial_root, launch_login_window_callback)
    initial_root.mainloop() # Start the Tkinter event loop

if __name__ == "__main__":
    main()
