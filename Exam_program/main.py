#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Üniversite Yönetim Sistemi
Python ve MySQL kullanılarak geliştirilmiş masaüstü uygulaması

Özellikler:
- Kullanıcı girişi ve kimlik doğrulama
- Admin paneli (kullanıcı yönetimi)
- Bölüm koordinatörü paneli (derslik, ders, program yönetimi)
- MySQL veritabanı entegrasyonu

Varsayılan Admin Bilgileri:
E-posta: admin@university.edu
Şifre: admin123
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# Proje dizinini Python path'ine ekle
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from login_window import LoginWindow
except ImportError as e:
    print(f"Modül import hatası: {e}")
    print("Lütfen gerekli dosyaların mevcut olduğundan emin olun.")
    sys.exit(1)




def main():
    """Ana fonksiyon"""
    print("=== Üniversite Yönetim Sistemi ===")
    print("Başlatılıyor...")

    try:
        app = LoginWindow()
        app.run()

    except Exception as e:
        print(f"Uygulama başlatma hatası: {e}")

        # Hata mesajı göster
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Hata", f"Uygulama başlatılırken bir hata oluştu:\n{e}")
        root.destroy()

        sys.exit(1)


if __name__ == "__main__":
    main()
