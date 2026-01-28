# Üniversite Yönetim Sistemi (University Management System)

Bu proje, üniversite bölümlerinin derslik, ders ve program yönetimini kolaylaştırmak amacıyla geliştirilmiş, Python ve MySQL tabanlı bir masaüstü uygulamasıdır. Özellikle Bölüm Koordinatörleri için derslik kapasiteleri, oturma düzenleri ve sınav/ders programı oluşturma süreçlerini dijitalleştirmeyi hedefler.

## 🚀 Özellikler

Uygulama temel olarak iki farklı kullanıcı rolü üzerine kurulmuştur: **Admin** ve **Koordinatör**.

### 🛠 Genel Özellikler
*   **Modern Arayüz:** `CustomTkinter` kütüphanesi ile geliştirilmiş, kullanıcı dostu ve modern bir arayüz.
*   **Güvenli Giriş:** Şifreli kimlik doğrulama sistemi.
*   **Veritabanı Entegrasyonu:** Tüm verilerin MySQL veritabanında güvenli ve ilişkisel olarak tutulması.

### 👤 Admin Paneli
*   **Kullanıcı Yönetimi:** Sisteme yeni koordinatör veya admin ekleme yetkisi.
*   **Bölüm Atama:** Koordinatörleri ilgili bölümlerle ilişkilendirme.

### 🎓 Koordinatör Paneli
*   **Derslik Yönetimi:**
    *   Yeni derslik ekleme (Kod, Kapasite, Boyutlar, Oturma Düzeni).
    *   Mevcut derslikleri listeleme, düzenleme ve silme.
    *   Derslik arama ve filtreleme.
*   **Görsel Oturma Düzeni:**
    *   Dersliklerin fiziksel yapısına göre (sıra/sütun) oturma düzeninin görsel olarak oluşturulması.
    *   Derslik doluluk ve kapasite analizi.
*   **Ders ve Program Yönetimi:** (Geliştirilme aşamasında) Ders ekleme ve haftalık program oluşturma altyapısı.

## 💻 Teknolojiler

Bu proje aşağıdaki açık kaynak teknolojiler kullanılarak geliştirilmiştir:

*   **Programlama Dili:** [Python 3.x](https://www.python.org/)
*   **Arayüz (GUI):** [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) (Modern Tkinter Wrapper), `tkinter`
*   **Veritabanı:** MySQL
*   **Veritabanı Bağlayıcısı:** `mysql-connector-python`
*   **Güvenlik:** `cryptography`, `hashlib`

## ⚙️ Kurulum ve Çalıştırma

Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin.

### Gereksinimler
*   Python 3.8 veya üzeri
*   MySQL Server

### Adım 1: Projeyi İndirin
```bash
git clone https://github.com/kullaniciadi/proje-adi.git
cd proje-adi
```

### Adım 2: Sanal Ortam Oluşturun (Önerilen)
```bash
python -m venv .venv
# Windows için:
.venv\Scripts\activate
# Linux/Mac için:
source .venv/bin/activate
```

### Adım 3: Kütüphaneleri Yükleyin
```bash
pip install -r requirements.txt
```

### Adım 4: Veritabanı Yapılandırması
1.  MySQL sunucunuzun çalıştığından emin olun.
2.  `database.py` dosyasını açın.
3.  `connect` fonksiyonu içindeki veritabanı bağlantı bilgilerini kendi sisteminize göre güncelleyin:

```python
self.connection = mysql.connector.connect(
    host='localhost',
    database='yazlab1_db2', # Veritabanı adı
    user='root',            # MySQL kullanıcı adı
    password='YOUR_PASSWORD' # Kendi MySQL şifrenizi girin
)
```
*> **Not:** Uygulama ilk çalıştırıldığında gerekli tablolar otomatik olarak oluşturulacaktır. Ancak veritabanı şemasını (database name) MySQL'de manuel olarak oluşturmanız gerekebilir.*

### Adım 5: Uygulamayı Başlatın
```bash
python main.py
```

## 🔑 Varsayılan Giriş Bilgileri

Uygulama ilk kez çalıştırıldığında veritabanı tabloları oluşturulur ve varsayılan bir yönetici hesabı tanımlanır:

*   **E-posta:** `admin@university.edu`
*   **Şifre:** `admin123`

*> Güvenliğiniz için ilk girişten sonra bu şifreyi değiştirmeniz veya yeni bir admin hesabı oluşturmanız önerilir.*

## 📂 Dosya Yapısı

*   `main.py`: Uygulamanın giriş noktası.
*   `login_window.py`: Giriş ekranı arayüzü ve mantığı.
*   `coordinator_window.py`: Koordinatör paneli ve derslik yönetim işlemleri.
*   `admin_window.py`: Admin paneli ve kullanıcı yönetimi.
*   `database.py`: Veritabanı bağlantısı ve sorgu işlemleri.
*   `requirements.txt`: Gerekli Python kütüphaneleri.

## 🤝 Katkıda Bulunma

1.  Bu repoyu fork edin.
2.  Yeni bir özellik dalı oluşturun (`git checkout -b feature/yeni-ozellik`).
3.  Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`).
4.  Dalınızı push edin (`git push origin feature/yeni-ozellik`).
5.  Bir Pull Request oluşturun.

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır. Daha fazla bilgi için `LICENSE` dosyasına bakınız.
