import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from database import DatabaseManager
from mysql.connector import Error

class CoordinatorWindow:
    def __init__(self, user, parent_root: ctk.CTk):
        self.user = user
        self.db = DatabaseManager()
        self.parent_root = parent_root

        # Create a child toplevel under the existing CTk root
        self.window = ctk.CTkToplevel(self.parent_root)
        self.window.title(f"Koordinatör Panel - {user['department_name']} - Hoş geldiniz, {user['name']}")
        self.window.geometry("900x700")
        self.window.focus()

        self.create_widgets()
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

    def create_widgets(self):
        """Koordinatör panel widget'larını oluştur"""
        # Ana ekranı göster
        self.show_main_screen()

    def show_main_screen(self):
        """Ana ekranı göster"""
        # Ana container
        main_container = ctk.CTkFrame(self.window, corner_radius=0)
        main_container.pack(fill="both", expand=True)

        # Sol sidebar
        self.sidebar = ctk.CTkFrame(main_container, width=250, corner_radius=0, fg_color=("#2B2B2B", "#1C1C1C"))
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Sidebar başlığı
        sidebar_title = ctk.CTkLabel(
            self.sidebar,
            text="Derslik Yönetim\nSistemi",
            font=ctk.CTkFont(size=18, weight="bold"),
            justify="center"
        )
        sidebar_title.pack(pady=(30, 20), padx=20)

        # Kullanıcı bilgisi
        user_info = ctk.CTkLabel(
            self.sidebar,
            text=f"Hoş geldiniz,\n{self.user['name']}",
            font=ctk.CTkFont(size=12),
            text_color=("#CCCCCC", "#CCCCCC"),
            justify="center"
        )
        user_info.pack(pady=(0, 30), padx=20)

        # Navigasyon butonları
        nav_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        nav_frame.pack(fill="x", padx=20)

        # Ana Sayfa butonu
        self.ana_sayfa_btn = ctk.CTkButton(
            nav_frame,
            text="🏠 Ana Sayfa",
            command=self.show_welcome_screen,
            width=200,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color=("#4CAF50", "#45A049"),
            hover_color=("#45A049", "#3D8B40")
        )
        self.ana_sayfa_btn.pack(pady=(0, 15))

        # Derslik Ekleme butonu
        self.derslik_ekle_btn = ctk.CTkButton(
            nav_frame,
            text="📚 Derslik Ekleme",
            command=self.show_derslik_ekleme,
            width=200,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color=("#3B8ED0", "#1F6AA5"),
            hover_color=("#36719F", "#144870")
        )
        self.derslik_ekle_btn.pack(pady=(0, 15))

        # Derslik Yönetimi butonu
        self.derslik_yonetim_btn = ctk.CTkButton(
            nav_frame,
            text="⚙️ Derslik Yönetimi",
            command=self.show_derslik_yonetim2,
            width=200,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color=("#6C5CE7", "#5849BE"),
            hover_color=("#5849BE", "#4B3DA6")
        )
        self.derslik_yonetim_btn.pack(pady=(0, 15))

        # Derslik Arama butonu (başlangıçta gizli)
        self.derslik_arama_btn = ctk.CTkButton(
            nav_frame,
            text="🔍 Derslik Arama",
            command=self.show_derslik_arama,
            width=200,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color=("#FF9800", "#F57C00"),
            hover_color=("#F57C00", "#EF6C00")
        )
        # Başlangıçta gizli, derslik varsa gösterilecek
        self.derslik_arama_btn.pack(pady=(0, 15))
        self.derslik_arama_btn.pack_forget()

        # İçerik alanı
        self.content_frame = ctk.CTkFrame(main_container, corner_radius=0)
        self.content_frame.pack(side="right", fill="both", expand=True)

        # Hoş geldiniz ekranı
        self.show_welcome_screen()
        
        # Derslik arama butonunu kontrol et
        self.check_and_update_search_button()

    def show_welcome_screen(self):
        """Hoş geldiniz ekranını göster"""
        # Mevcut içeriği temizle
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Ana hoş geldiniz frame'i
        welcome_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        welcome_frame.pack(expand=True, fill="both")

        # Merkezi içerik
        center_frame = ctk.CTkFrame(welcome_frame, width=600, height=400, corner_radius=20)
        center_frame.pack(expand=True)
        center_frame.pack_propagate(False)

        # Hoş geldiniz başlığı
        welcome_title = ctk.CTkLabel(
            center_frame,
            text=f"Hoş Geldiniz, {self.user['name']}",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=("#2B2B2B", "#FFFFFF")
        )
        welcome_title.pack(pady=(40, 20))

        # Alt başlık
        subtitle = ctk.CTkLabel(
            center_frame,
            text=f"Bölüm: {self.user['department_name']}",
            font=ctk.CTkFont(size=18),
            text_color=("#666666", "#CCCCCC")
        )
        subtitle.pack(pady=(0, 30))

        # Açıklama metni
        description = ctk.CTkLabel(
            center_frame,
            text="Derslik yönetim sistemini kullanarak\nsınıflarınızı kolayca yönetebilirsiniz.",
            font=ctk.CTkFont(size=16),
            text_color=("#555555", "#BBBBBB"),
            justify="center"
        )
        description.pack(pady=(0, 40))

        # Kullanım talimatları
        instructions_frame = ctk.CTkFrame(center_frame, fg_color="transparent")
        instructions_frame.pack(pady=(0, 40))

        instructions_text = ctk.CTkLabel(
            instructions_frame,
            text="Sol menüden istediğiniz işlemi seçebilirsiniz.\n• Ana Sayfa: Bu ekrana dönmek için\n• Derslik Ekleme: Yeni derslik eklemek için\n• Derslik Yönetimi: Mevcut derslikleri görüntülemek için",
            font=ctk.CTkFont(size=14),
            text_color=("#666666", "#AAAAAA"),
            justify="left"
        )
        instructions_text.pack()

    def check_and_update_search_button(self):
        """Derslik arama butonunu kontrol et ve göster/gizle"""
        try:
            cursor = self.db.connection.cursor()
            cursor.execute(
                "SELECT COUNT(*) as count FROM classrooms WHERE department_id = %s",
                (self.user['department_id'],)
            )
            result = cursor.fetchone()
            classroom_count = result[0] if result else 0
            
            if classroom_count > 0:
                # Derslik varsa butonu göster
                self.derslik_arama_btn.pack(pady=(0, 15))
            else:
                # Derslik yoksa butonu gizle
                self.derslik_arama_btn.pack_forget()
                
        except Error as e:
            print(f"Derslik sayısı kontrol edilirken hata: {e}")
        finally:
            cursor.close()

    def show_derslik_arama(self):
        """Derslik arama ekranını göster"""
        # Mevcut içeriği temizle
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Başlık
        title_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        title_frame.pack(fill="x", padx=40, pady=(30, 20))

        title = ctk.CTkLabel(
            title_frame,
            text="🔍 Derslik Arama",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(anchor="w")

        # Arama frame'i
        search_frame = ctk.CTkFrame(self.content_frame, corner_radius=20)
        search_frame.pack(fill="x", padx=40, pady=(0, 20))

        # Arama çubuğu
        search_label = ctk.CTkLabel(
            search_frame,
            text="Derslik Kodu Girin:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        #search_label.pack(pady=(20, 10))
        search_label.pack(side="left",padx=(20,20),pady=(10, 10))

        # Arama input ve buton
        input_frame = ctk.CTkFrame(search_frame, fg_color="transparent")
        input_frame.pack(fill="x",side="left" ,padx=(20,40), pady=(10, 10))

        self.search_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="Örn: 3001, 3002, 3003",
            width=300,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.search_entry.pack(side="left", padx=(0, 10))

        search_btn = ctk.CTkButton(
            input_frame,
            text="🔍 Ara",
            command=self.search_classroom,
            width=100,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=8,
            fg_color=("#4CAF50", "#45A049"),
            hover_color=("#45A049", "#3D8B40")
        )
        search_btn.pack(side="left")

        # Enter tuşu ile arama
        self.search_entry.bind('<Return>', lambda e: self.search_classroom())

        # Sonuç alanı
        self.result_frame = ctk.CTkFrame(self.content_frame, corner_radius=20)
        self.result_frame.pack(fill="both", expand=True, padx=40, pady=(0, 40))

        # Başlangıç mesajı
        initial_label = ctk.CTkLabel(
            self.result_frame,
            text="Derslik kodunu girip arama yapın",
            font=ctk.CTkFont(size=16),
            text_color=("#666666", "#AAAAAA")
        )
        initial_label.pack(expand=True)

    def search_classroom(self):
        """Derslik arama işlemi"""
        classroom_code = self.search_entry.get().strip()
        
        if not classroom_code:
            messagebox.showerror("Hata", "Lütfen derslik kodu girin!")
            return

        try:
            cursor = self.db.connection.cursor(dictionary=True)
            cursor.execute("""
                SELECT classroom_code, name, capacity, row_count, column_count, seat_layout 
                FROM classrooms 
                WHERE classroom_code = %s AND department_id = %s
            """, (classroom_code, self.user['department_id']))
            
            classroom = cursor.fetchone()
            
            if classroom:
                self.show_classroom_layout(classroom)
            else:
                messagebox.showerror("Hata", "Bu derslik kodu bulunamadı!")
                
        except Error as e:
            messagebox.showerror("Hata", f"Arama sırasında bir hata oluştu: {e}")
        finally:
            cursor.close()

    def show_classroom_layout(self, classroom):
        """Derslik oturma düzenini göster"""
        # Sonuç frame'ini temizle
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        # Derslik bilgileri
        info_frame = ctk.CTkFrame(self.result_frame, corner_radius=15)
        info_frame.pack(fill="x", padx=20, pady=20)

        # Derslik adı
        name_label = ctk.CTkLabel(
            info_frame,
            text=f"🚪 {classroom['name']}",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        name_label.pack(pady=(15, 5))

        # Derslik kodu
        code_label = ctk.CTkLabel(
            info_frame,
            text=f"Kod: {classroom['classroom_code']}",
            font=ctk.CTkFont(size=14),
            text_color=("#666666", "#AAAAAA")
        )
        code_label.pack(pady=(0, 10))

        # Bilgi satırı
        info_text = f"Kapasite: {classroom['capacity']} | Enine: {classroom['row_count']} | Boyuna: {classroom['column_count']} | Sıra Yapısı: {classroom['seat_layout']}"
        details_label = ctk.CTkLabel(
            info_frame,
            text=info_text,
            font=ctk.CTkFont(size=12),
            text_color=("#555555", "#BBBBBB")
        )
        details_label.pack(pady=(0, 15))

        # Oturma düzeni görselleştirmesi
        layout_frame = ctk.CTkFrame(self.result_frame, corner_radius=15)
        layout_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Başlık
        layout_title = ctk.CTkLabel(
            layout_frame,
            text="📐 Oturma Düzeni",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        layout_title.pack(pady=(15, 10))

        # Oturma düzeni canvas'ı
        canvas_frame = ctk.CTkFrame(layout_frame, fg_color="transparent")
        canvas_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Canvas oluştur
        canvas = tk.Canvas(
            canvas_frame,
            bg="#FFFFFF",
            highlightthickness=0,
            relief="flat"
        )
        canvas.pack(fill="both", expand=True)

        # Scrollbar ekle
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        # Oturma düzenini çiz
        self.draw_seating_layout(canvas, classroom)

        # Scrollbar'ı canvas'a bağla
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

    def draw_seating_layout(self, canvas, classroom):
        """Oturma düzenini çiz"""
        rows = classroom['row_count']
        cols = classroom['column_count']
        seat_layout = classroom['seat_layout']
        
        # Canvas boyutlarını hesapla
        seat_width = 30
        seat_height = 30
        seat_spacing = 5
        group_spacing = 15
        
        # Genel boyutlar
        total_width = cols * (seat_width + seat_spacing) + group_spacing
        total_height = rows * (seat_height + seat_spacing) + 50
        
        # Canvas boyutunu ayarla
        canvas.configure(scrollregion=(0, 0, total_width, total_height))
        
        # Sıra yapısını parse et (örn: "2-2-2" -> [2, 2, 2])
        try:
            seat_groups = [int(x) for x in str(seat_layout).split('-')]
        except:
            seat_groups = [1] * cols  # Varsayılan olarak her sütun 1 kişilik
        
        # Her sıra için
        for row in range(rows):
            y_pos = 20 + row * (seat_height + seat_spacing)
            
            # Her sütun için
            x_pos = 20
            for col in range(cols):
                # Sıra grubu belirle
                group_size = seat_groups[col % len(seat_groups)]
                
                # Koltuk grubunu çiz
                for seat in range(group_size):
                    seat_x = x_pos + seat * (seat_width + 2)
                    seat_y = y_pos
                    
                    # Koltuk çiz
                    canvas.create_rectangle(
                        seat_x, seat_y, 
                        seat_x + seat_width, seat_y + seat_height,
                        fill="#E3F2FD",  # Açık mavi
                        outline="#1976D2",  # Koyu mavi
                        width=2
                    )
                    
                    # Koltuk numarası
                    seat_num = row * cols + col + 1
                    canvas.create_text(
                        seat_x + seat_width//2, seat_y + seat_height//2,
                        text=str(seat_num),
                        font=("Arial", 8, "bold"),
                        fill="#1976D2"
                    )
                
                # Sütun arası boşluk
                x_pos += group_size * (seat_width + 2) + seat_spacing
            
            # Sıra numarası
            canvas.create_text(
                5, y_pos + seat_height//2,
                text=f"S{row+1}",
                font=("Arial", 10, "bold"),
                fill="#666666",
                anchor="e"
            )
        
        # Sütun numaraları
        for col in range(cols):
            x_pos = 20 + col * (seat_width + seat_spacing)
            canvas.create_text(
                x_pos + seat_width//2, 5,
                text=f"C{col+1}",
                font=("Arial", 10, "bold"),
                fill="#666666"
            )
        
        # Başlık
        canvas.create_text(
            total_width//2, 5,
            text=f"Oturma Düzeni - {classroom['name']}",
            font=("Arial", 12, "bold"),
            fill="#333333"
        )

    def show_derslik_ekleme(self):
        """Derslik ekleme ekranını göster"""
        # Mevcut içeriği temizle
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Derslik ekleme frame'i
        add_frame = ctk.CTkFrame(self.content_frame, corner_radius=20)
        add_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Başlık
        title_label = ctk.CTkLabel(
            add_frame,
            text="Yeni Derslik Ekleme",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=(30, 20))

        # Form alanları
        form_frame = ctk.CTkFrame(add_frame, fg_color="transparent")
        form_frame.pack(expand=True, fill="both", padx=40)

        # İlk satır
        row1 = ctk.CTkFrame(form_frame, fg_color="transparent")
        row1.pack(fill="x", pady=15)

        ttk.Label(row1, text="Derslik Kodu:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        self.classroom_code_entry = ctk.CTkEntry(row1, width=120, height=35, placeholder_text="Örn: A101")
        self.classroom_code_entry.pack(side="left", padx=(0, 30))

        ttk.Label(row1, text="Derslik Adı:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        self.classroom_name_entry = ctk.CTkEntry(row1, width=150, height=35, placeholder_text="Örn: Amfi 1")
        self.classroom_name_entry.pack(side="left", padx=(0, 30))

        ttk.Label(row1, text="Kapasite:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        self.capacity_entry = ctk.CTkEntry(row1, width=80, height=35, placeholder_text="50")
        self.capacity_entry.pack(side="left")

        # İkinci satır
        row2 = ctk.CTkFrame(form_frame, fg_color="transparent")
        row2.pack(fill="x", pady=15)

        ttk.Label(row2, text="Enine Sıra:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        self.row_count_entry = ctk.CTkEntry(row2, width=80, height=35, placeholder_text="5")
        self.row_count_entry.pack(side="left", padx=(0, 30))

        ttk.Label(row2, text="Boyuna Sıra:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        self.column_count_entry = ctk.CTkEntry(row2, width=80, height=35, placeholder_text="10")
        self.column_count_entry.pack(side="left", padx=(0, 30))

        ttk.Label(row2, text="Sıra Yapısı:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        self.seat_layout_entry = ctk.CTkEntry(row2, width=80, height=35, placeholder_text="2-2-2")
        self.seat_layout_entry.pack(side="left")

        # Butonlar
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.pack(pady=30)

        save_btn = ctk.CTkButton(
            button_frame,
            text="💾 Kaydet",
            command=self.add_classroom,
            width=150,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10,
            fg_color=("#4CAF50", "#45A049"),
            hover_color=("#45A049", "#3D8B40")
        )
        save_btn.pack(side="left", padx=15)

        clear_btn = ctk.CTkButton(
            button_frame,
            text="🗑️ Temizle",
            command=self.clear_form,
            width=150,
            height=50,
            font=ctk.CTkFont(size=16),
            corner_radius=10,
            fg_color=("#FF9800", "#F57C00"),
            hover_color=("#F57C00", "#EF6C00")
        )
        clear_btn.pack(side="left", padx=15)

    def show_derslik_yonetim2(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Başlık
        title_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        title_frame.pack(fill="x", padx=40, pady=(30, 20))

        title = ctk.CTkLabel(
            title_frame,
            text="⚙️ Derslik Yönetimi",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(anchor="w")

        # Liste frame
        list_frame = ctk.CTkScrollableFrame(
            self.content_frame,
            corner_radius=15
        )
        list_frame.pack(fill="both", expand=True, padx=40, pady=(0, 30))

        # Örnek derslikler
        derslikler=self.load_classrooms2()

        for derslik in derslikler:
            item_frame = ctk.CTkFrame(list_frame, corner_radius=10, height=80)
            item_frame.pack(fill="x", pady=8, padx=10)
            item_frame.pack_propagate(False)

            # Derslik bilgileri
            info_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=20)

            name_label = ctk.CTkLabel(
                info_frame,
                text=f"🚪 {derslik['name']}",
                font=ctk.CTkFont(size=18, weight="bold")
            )
            name_label.pack(anchor="w", pady=(10, 2))

            details_label = ctk.CTkLabel(
                info_frame,
                text=f"Kapasite: {derslik['capacity']} | Derslik Kodu: {derslik['classroom_code']}",
                font=ctk.CTkFont(size=13),
                text_color="gray"
            )
            details_label.pack(anchor="w")

            # Düzenle butonu
            edit_btn = ctk.CTkButton(
                item_frame,
                text="Düzenle",
                width=100,
                height=35,
                corner_radius=8,
                command=lambda c=derslik: self.edit_classroom(c)
            )
            edit_btn.pack(side="right", padx=10)

            # Sil butonu
            delete_btn = ctk.CTkButton(
                item_frame,
                text="Sil",
                width=100,
                height=35,
                corner_radius=8,
                fg_color="#E74C3C",
                hover_color="#C0392B",
                command=lambda c=derslik: self.delete_classroom(c)
            )
            delete_btn.pack(side="right", padx=5)




    def edit_classroom(self, classroom):
        """Derslik düzenleme dialogunu aç"""
        # Düzenleme penceresi
        edit_window = ctk.CTkToplevel(self.window)
        edit_window.title(f"Derslik Düzenle - {classroom['name']}")
        edit_window.geometry("500x400")
        edit_window.focus()
        
        # Ana frame
        main_frame = ctk.CTkFrame(edit_window, corner_radius=20)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Başlık
        title_label = ctk.CTkLabel(
            main_frame,
            text="Derslik Bilgilerini Düzenle",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.pack(pady=(20, 30))
        
        # Form alanları
        form_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, padx=30)
        
        # Derslik Kodu (değiştirilemez)
        ttk.Label(form_frame, text="Derslik Kodu:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 5))
        code_label = ctk.CTkLabel(
            form_frame,
            text=classroom['classroom_code'],
            font=ctk.CTkFont(size=14),
            fg_color=("#E0E0E0", "#404040")
        )
        code_label.pack(fill="x", pady=(0, 15))
        
        # Derslik Adı
        ttk.Label(form_frame, text="Derslik Adı:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 5))
        name_entry = ctk.CTkEntry(form_frame, width=300, height=35, placeholder_text="Derslik adı")
        name_entry.pack(fill="x", pady=(0, 15))
        name_entry.insert(0, classroom['name'])
        
        # Kapasite
        ttk.Label(form_frame, text="Kapasite:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 5))
        capacity_entry = ctk.CTkEntry(form_frame, width=300, height=35, placeholder_text="Kapasite")
        capacity_entry.pack(fill="x", pady=(0, 15))
        capacity_entry.insert(0, str(classroom['capacity']))
        
        # Enine Sıra
        ttk.Label(form_frame, text="Enine Sıra:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 5))
        row_entry = ctk.CTkEntry(form_frame, width=300, height=35, placeholder_text="Enine sıra sayısı")
        row_entry.pack(fill="x", pady=(0, 15))
        row_entry.insert(0, str(classroom['row_count']))
        
        # Boyuna Sıra
        ttk.Label(form_frame, text="Boyuna Sıra:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 5))
        column_entry = ctk.CTkEntry(form_frame, width=300, height=35, placeholder_text="Boyuna sıra sayısı")
        column_entry.pack(fill="x", pady=(0, 15))
        column_entry.insert(0, str(classroom['column_count']))
        
        # Sıra Yapısı
        ttk.Label(form_frame, text="Sıra Yapısı:", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 5))
        seat_entry = ctk.CTkEntry(form_frame, width=300, height=35, placeholder_text="Sıra yapısı")
        seat_entry.pack(fill="x", pady=(0, 20))
        seat_entry.insert(0, str(classroom['seat_layout']))
        
        # Butonlar
        button_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        button_frame.pack(fill="x", pady=(0, 20))
        
        def save_changes():
            """Değişiklikleri kaydet"""
            new_name = name_entry.get().strip()
            new_capacity = capacity_entry.get().strip()
            new_row = row_entry.get().strip()
            new_column = column_entry.get().strip()
            new_seat = seat_entry.get().strip()
            
            # Validasyon
            if not all([new_name, new_capacity, new_row, new_column, new_seat]):
                messagebox.showerror("Hata", "Lütfen tüm alanları doldurun!")
                return
            
            try:
                new_capacity = int(new_capacity)
                new_row = int(new_row)
                new_column = int(new_column)
                new_seat = int(new_seat)
                
                if new_capacity <= 0 or new_row <= 0 or new_column <= 0 or new_seat <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Hata", "Sayısal alanlar geçerli pozitif sayılar olmalıdır!")
                return
            
            # Veritabanını güncelle
            try:
                cursor = self.db.connection.cursor()
                cursor.execute("""
                    UPDATE classrooms 
                    SET name = %s, capacity = %s, row_count = %s, column_count = %s, seat_layout = %s
                    WHERE classroom_code = %s AND department_id = %s
                """, (new_name, new_capacity, new_row, new_column, new_seat, classroom['classroom_code'], self.user['department_id']))
                
                if cursor.rowcount > 0:
                    self.db.connection.commit()
                    messagebox.showinfo("Başarılı", "Derslik bilgileri başarıyla güncellendi!")
                    edit_window.destroy()
                    # Listeyi yenile
                    self.show_derslik_yonetim2()
                else:
                    messagebox.showerror("Hata", "Derslik güncellenemedi!")
                    
            except Error as e:
                messagebox.showerror("Hata", f"Derslik güncellenirken bir hata oluştu: {e}")
            finally:
                cursor.close()
        
        # Kaydet butonu
        save_btn = ctk.CTkButton(
            button_frame,
            text="💾 Kaydet",
            command=save_changes,
            width=120,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=8,
            fg_color=("#4CAF50", "#45A049"),
            hover_color=("#45A049", "#3D8B40")
        )
        save_btn.pack(side="left", padx=(0, 10))
        
        # İptal butonu
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="❌ İptal",
            command=edit_window.destroy,
            width=120,
            height=40,
            font=ctk.CTkFont(size=14),
            corner_radius=8,
            fg_color=("#F44336", "#D32F2F"),
            hover_color=("#D32F2F", "#B71C1C")
        )
        cancel_btn.pack(side="left")

    def delete_classroom(self, classroom):
        """Dersliği veritabanından sil"""
        # Onay mesajı
        result = messagebox.askyesno(
            "Derslik Silme Onayı", 
            f"'{classroom['name']}' dersliğini silmek istediğinizden emin misiniz?\n\nBu işlem geri alınamaz!"
        )
        
        if result:
            try:
                cursor = self.db.connection.cursor()
                cursor.execute(
                    "DELETE FROM classrooms WHERE classroom_code = %s AND department_id = %s",
                    (classroom['classroom_code'], self.user['department_id'])
                )
                
                if cursor.rowcount > 0:
                    self.db.connection.commit()
                    messagebox.showinfo("Başarılı", f"'{classroom['name']}' dersliği başarıyla silindi!")
                    # Listeyi yenile
                    self.show_derslik_yonetim2()
                    # Derslik arama butonunu güncelle
                    self.check_and_update_search_button()
                else:
                    messagebox.showerror("Hata", "Derslik silinemedi!")
                    
            except Error as e:
                messagebox.showerror("Hata", f"Derslik silinirken bir hata oluştu: {e}")
            finally:
                cursor.close()

    def clear_form(self):
        """Form alanlarını temizle"""
        self.classroom_code_entry.delete(0, tk.END)
        self.classroom_name_entry.delete(0, tk.END)
        self.capacity_entry.delete(0, tk.END)
        self.row_count_entry.delete(0, tk.END)
        self.column_count_entry.delete(0, tk.END)
        self.seat_layout_entry.delete(0, tk.END)

    def add_classroom(self):
        """Yeni derslik ekle"""
        classroom_code = self.classroom_code_entry.get().strip()
        name = self.classroom_name_entry.get().strip()
        capacity = self.capacity_entry.get().strip()
        row_count = self.row_count_entry.get().strip()
        column_count = self.column_count_entry.get().strip()
        seat_layout = self.seat_layout_entry.get().strip()

        if not all([classroom_code, name, capacity, row_count, column_count, seat_layout]):
            messagebox.showerror("Hata", "Lütfen tüm alanları doldurun!")
            return

        try:
            capacity = int(capacity)
            row_count = int(row_count)
            column_count = int(column_count)
            seat_layout_int = int(seat_layout)

            if capacity <= 0 or row_count <= 0 or column_count <= 0 or seat_layout_int <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Hata", "Sayısal alanlar geçerli pozitif sayılar olmalıdır!")
            return

        cursor = self.db.connection.cursor()
        try:
            cursor.execute("""
                INSERT INTO classrooms (classroom_code, name, capacity, row_count, column_count, seat_layout, department_id, created_by) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (classroom_code, name, capacity, row_count, column_count, seat_layout, self.user['department_id'], self.user['id']))

            self.db.connection.commit()
            messagebox.showinfo("Başarılı", "Derslik başarıyla eklendi!")

            # Ana sayfaya dön
            self.show_welcome_screen()
            # Derslik arama butonunu güncelle
            self.check_and_update_search_button()

        except Error as e:
            if "Duplicate entry" in str(e):
                messagebox.showerror("Hata", "Bu derslik kodu zaten kullanılıyor!")
            else:
                messagebox.showerror("Hata", f"Derslik eklenirken bir hata oluştu: {e}")
        finally:
            cursor.close()

    def load_classrooms2(self):
        cursor = self.db.connection.cursor(dictionary=True)
        try:
            cursor.execute("""
                        SELECT classroom_code, name, capacity, row_count, column_count, seat_layout, created_at 
                        FROM classrooms 
                        WHERE department_id = %s 
                        ORDER BY classroom_code
                    """, (self.user['department_id'],))

            classrooms = cursor.fetchall()
        finally:
            cursor.close()
            return classrooms


    def load_classroom_options(self):
        """Derslik seçeneklerini yükle (gelecekte başka sekmeler için kullanılabilir)"""
        # Bu method şu anda kullanılmıyor ama gelecekte program yönetimi sekmesi için gerekli olabilir
        pass

    def on_closing(self):
        """Pencere kapatılırken"""
        self.db.close_connection()
        # Destroy the child window and quit the app by destroying the parent root
        try:
            self.window.destroy()
        finally:
            # Ensure the whole app exits
            self.parent_root.destroy()

    def run(self):
        """Child windows don't start mainloop; kept for API compatibility"""
        # Wait for the window to close if explicitly called
        self.window.wait_window()
