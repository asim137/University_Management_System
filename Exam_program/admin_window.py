import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from database import DatabaseManager

class AdminWindow:
    def __init__(self, user, parent_root: ctk.CTk):
        self.user = user
        self.db = DatabaseManager()
        self.parent_root = parent_root

        # Create a child toplevel under the existing CTk root
        self.window = ctk.CTkToplevel(self.parent_root)
        self.window.title(f"Admin Panel - Hoş geldiniz, {user['name']}")
        self.window.geometry("800x600")
        
        self.create_widgets()
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def create_widgets(self):
        """Admin panel widget'larını oluştur"""
        # Ana notebook (sekmeler)
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Kullanıcı yönetimi sekmesi
        self.create_user_management_tab()
        
        # Sistem bilgileri sekmesi
        self.create_system_info_tab()
        
    def create_user_management_tab(self):
        """Kullanıcı yönetimi sekmesini oluştur"""
        user_frame = ttk.Frame(self.notebook)
        self.notebook.add(user_frame, text="Kullanıcı Yönetimi")
        
        # Başlık
        title_label = ttk.Label(user_frame, text="Kullanıcı Yönetimi", 
                               font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Yeni kullanıcı ekleme frame'i
        add_frame = ttk.LabelFrame(user_frame, text="Yeni Kullanıcı Ekle", padding="10")
        add_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Kullanıcı bilgileri
        ttk.Label(add_frame, text="Ad Soyad:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.name_entry = ttk.Entry(add_frame, width=25)
        self.name_entry.grid(row=0, column=1, pady=2, padx=(5, 10))
        
        ttk.Label(add_frame, text="E-posta:").grid(row=0, column=2, sticky=tk.W, pady=2)
        self.email_entry = ttk.Entry(add_frame, width=25)
        self.email_entry.grid(row=0, column=3, pady=2, padx=(5, 0))
        
        ttk.Label(add_frame, text="Şifre:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.password_entry = ttk.Entry(add_frame, width=25, show="*")
        self.password_entry.grid(row=1, column=1, pady=2, padx=(5, 10))
        
        ttk.Label(add_frame, text="Kullanıcı Tipi:").grid(row=1, column=2, sticky=tk.W, pady=2)
        self.user_type_var = tk.StringVar(value="coordinator")
        user_type_combo = ttk.Combobox(add_frame, textvariable=self.user_type_var, 
                                      values=["coordinator"], state="readonly", width=22)
        user_type_combo.grid(row=1, column=3, pady=2, padx=(5, 0))
        
        ttk.Label(add_frame, text="Bölüm:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.department_var = tk.StringVar()
        self.department_combo = ttk.Combobox(add_frame, textvariable=self.department_var, 
                                            state="readonly", width=22)
        self.department_combo.grid(row=2, column=1, pady=2, padx=(5, 10))
        
        # Bölümleri yükle
        self.load_departments()
        
        # Kullanıcı ekle butonu
        add_button = ttk.Button(add_frame, text="Kullanıcı Ekle", command=self.add_user)
        add_button.grid(row=2, column=2, columnspan=2, pady=10, padx=(5, 0))
        
        # Mevcut kullanıcılar listesi
        list_frame = ttk.LabelFrame(user_frame, text="Mevcut Kullanıcılar", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Treeview ile kullanıcı listesi
        columns = ("ID", "Ad Soyad", "E-posta", "Kullanıcı Tipi", "Bölüm")
        self.user_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=10)
        
        for col in columns:
            self.user_tree.heading(col, text=col)
            self.user_tree.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.user_tree.yview)
        self.user_tree.configure(yscrollcommand=scrollbar.set)
        
        self.user_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Kullanıcıları yükle
        self.load_users()
        
    def create_system_info_tab(self):
        """Sistem bilgileri sekmesini oluştur"""
        info_frame = ttk.Frame(self.notebook)
        self.notebook.add(info_frame, text="Sistem Bilgileri")
        
        # Başlık
        title_label = ttk.Label(info_frame, text="Sistem Bilgileri", 
                               font=("Arial", 14, "bold"))
        title_label.pack(pady=10)
        
        # Sistem istatistikleri
        stats_frame = ttk.LabelFrame(info_frame, text="İstatistikler", padding="10")
        stats_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # İstatistik bilgileri
        self.stats_text = tk.Text(stats_frame, height=10, width=70)
        self.stats_text.pack(pady=10)
        
        # İstatistikleri yükle
        self.load_statistics()
        
    def load_departments(self):
        """Bölümleri yükle"""
        departments = self.db.get_departments()
        dept_names = [dept['name'] for dept in departments]
        self.department_combo['values'] = dept_names
        
    def add_user(self):
        """Yeni kullanıcı ekle"""
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()
        user_type = self.user_type_var.get()
        department_name = self.department_var.get()
        
        # Validasyon
        if not all([name, email, password, department_name]):
            messagebox.showerror("Hata", "Lütfen tüm alanları doldurun!")
            return
        
        if user_type == "coordinator" and not department_name:
            messagebox.showerror("Hata", "Koordinatör için bölüm seçimi zorunludur!")
            return
        
        # Bölüm ID'sini bul
        departments = self.db.get_departments()
        department_id = None
        for dept in departments:
            if dept['name'] == department_name:
                department_id = dept['id']
                break
        
        if department_id is None:
            messagebox.showerror("Hata", "Seçilen bölüm bulunamadı!")
            return
        
        # Kullanıcıyı ekle
        if self.db.create_user(name, email, password, user_type, department_id):
            messagebox.showinfo("Başarılı", "Kullanıcı başarıyla eklendi!")
            # Formu temizle
            self.name_entry.delete(0, tk.END)
            self.email_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            # Kullanıcı listesini yenile
            self.load_users()
        else:
            messagebox.showerror("Hata", "Kullanıcı eklenirken bir hata oluştu!")
    
    def load_users(self):
        """Kullanıcıları yükle"""
        # Mevcut öğeleri temizle
        for item in self.user_tree.get_children():
            self.user_tree.delete(item)
        
        users = self.db.get_users()
        for user in users:
            department_name = user['department_name'] if user['department_name'] else "Yok"
            self.user_tree.insert("", tk.END, values=(
                user['id'],
                user['name'],
                user['email'],
                user['user_type'],
                department_name
            ))
    
    def load_statistics(self):
        """Sistem istatistiklerini yükle"""
        self.stats_text.delete(1.0, tk.END)
        
        # Temel istatistikler
        stats = []
        stats.append("=== SİSTEM İSTATİSTİKLERİ ===\n")
        stats.append(f"Toplam Kullanıcı Sayısı: {len(self.db.get_users())}")
        stats.append(f"Admin Sayısı: {len([u for u in self.db.get_users() if u['user_type'] == 'admin'])}")
        stats.append(f"Koordinatör Sayısı: {len([u for u in self.db.get_users() if u['user_type'] == 'coordinator'])}")
        stats.append(f"Toplam Bölüm Sayısı: {len(self.db.get_departments())}")
        stats.append("\n=== BÖLÜMLER ===")
        
        departments = self.db.get_departments()
        for dept in departments:
            coord_count = len([u for u in self.db.get_users() if u['department_id'] == dept['id']])
            stats.append(f"{dept['name']}: {coord_count} koordinatör")
        
        self.stats_text.insert(tk.END, "\n".join(stats))
        self.stats_text.config(state=tk.DISABLED)
    
    def on_closing(self):
        """Pencere kapatılırken"""
        self.db.close_connection()
        try:
            self.window.destroy()
        finally:
            self.parent_root.destroy()
    
    def run(self):
        """Child windows don't start mainloop; kept for API compatibility"""
        self.window.wait_window()
