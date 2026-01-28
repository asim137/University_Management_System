import customtkinter as ctk
from tkinter import messagebox
import tkinter as tk
from database import DatabaseManager


class LoginWindow:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Derslik Yönetim Sistemi")
        self.root.geometry("900x600")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Login durumu
        self.logged_in = False

        # Login ekranını göster
        self.show_login()


    def show_login(self):
        # Login frame
        self.login_frame = ctk.CTkFrame(self.root, corner_radius=20)
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Başlık
        title_label = ctk.CTkLabel(
            self.login_frame,
            text="Derslik Yönetim Sistemi",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(pady=(40, 10), padx=60)

        subtitle_label = ctk.CTkLabel(
            self.login_frame,
            text="Giriş Yapın",
            font=ctk.CTkFont(size=16),
            text_color="gray"
        )
        subtitle_label.pack(pady=(0, 30))

        # Kullanıcı adı
        self.email_entry = ctk.CTkEntry(
            self.login_frame,
            placeholder_text="Kullanıcı Adı",
            width=300,
            height=45,
            font=ctk.CTkFont(size=14)
        )
        self.email_entry.pack(pady=12, padx=40)

        # Şifre
        self.password_entry = ctk.CTkEntry(
            self.login_frame,
            placeholder_text="Şifre",
            show="•",
            width=300,
            height=45,
            font=ctk.CTkFont(size=14)
        )
        self.password_entry.pack(pady=12, padx=40)

        # Giriş butonu
        login_button = ctk.CTkButton(
            self.login_frame,
            text="Giriş Yap",
            command=self.login,
            width=300,
            height=45,
            font=ctk.CTkFont(size=15, weight="bold"),
            corner_radius=10
        )
        login_button.pack(pady=(20, 40), padx=40)

        self.email_entry.insert(0, "hasanadanir34@gmail.com")
        self.password_entry.insert(0, "1234")

        # Enter tuşu ile giriş
        self.password_entry.bind('<Return>', lambda e: self.login())

    def login(self):
        self.db = DatabaseManager()
        """Kullanıcı girişi"""
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()



        if not email or not password:
            messagebox.showerror("Hata", "Lütfen e-posta ve şifre alanlarını doldurun!")
            return

        user = self.db.authenticate_user(email, password)

        if user:
            # Ana kök penceresini gizle, child pencereler CTkToplevel olarak açılacak
            self.root.withdraw()
            # Kullanıcı tipine göre ilgili pencereyi aç
            if user['user_type'] == 'admin':
                from admin_window import AdminWindow
                if self.db.connection and self.db.connection.is_connected():
                    self.db.connection.close()
                AdminWindow(user, self.root)
            else:
                from coordinator_window import CoordinatorWindow
                if self.db.connection and self.db.connection.is_connected():
                    self.db.connection.close()
                CoordinatorWindow(user, self.root)
        else:
            messagebox.showerror("Hata", "Geçersiz e-posta veya şifre!")

        if self.db.connection and self.db.connection.is_connected():
            self.db.connection.close()

    def run(self):
        """Uygulamayı çalıştır"""
        self.root.mainloop()