import mysql.connector
from mysql.connector import Error
import hashlib
import os

class DatabaseManager:
    def __init__(self):
        self.connection = None
        self.connect()

        
    def connect(self):
        """MySQL veritabanına bağlan"""
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                database='yazlab1_db2',
                user='root',
                password='Hasan.34'  # MySQL şifrenizi buraya girin
            )
            
            if self.connection.is_connected():
                print("MySQL veritabanına başarıyla bağlandı")
                #self.create_tables()
                #self.create_default_admin()
                
        except Error as e:
            print(f"Veritabanı bağlantı hatası: {e}")
            
    def create_tables(self):
        """Gerekli tabloları oluştur"""
        cursor = self.connection.cursor()
        
        # Bölümler tablosu
        create_departments_table = """
        CREATE TABLE IF NOT EXISTS departments (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL UNIQUE
        )
        """
        
        # Kullanıcılar tablosu
        create_users_table = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL,
            user_type ENUM('admin', 'coordinator') NOT NULL,
            department_id INT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (department_id) REFERENCES departments(id)
        )
        """
        
        # Derslikler tablosu
        create_classrooms_table = """
        CREATE TABLE IF NOT EXISTS classrooms (
            id INT AUTO_INCREMENT PRIMARY KEY,
            classroom_code VARCHAR(20) NOT NULL UNIQUE,
            name VARCHAR(50) NOT NULL,
            capacity INT NOT NULL,
            row_count INT NOT NULL,
            column_count INT NOT NULL,
            seat_layout VARCHAR(10) NOT NULL,
            department_id INT NOT NULL,
            created_by INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (department_id) REFERENCES departments(id),
            FOREIGN KEY (created_by) REFERENCES users(id)
        )
        """
        
        # Dersler tablosu
        create_courses_table = """
        CREATE TABLE IF NOT EXISTS courses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            code VARCHAR(20) NOT NULL,
            department_id INT NOT NULL,
            created_by INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (department_id) REFERENCES departments(id),
            FOREIGN KEY (created_by) REFERENCES users(id)
        )
        """
        
        # Programlar tablosu
        create_programs_table = """
        CREATE TABLE IF NOT EXISTS programs (
            id INT AUTO_INCREMENT PRIMARY KEY,
            course_id INT NOT NULL,
            classroom_id INT NOT NULL,
            day_of_week ENUM('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday') NOT NULL,
            start_time TIME NOT NULL,
            end_time TIME NOT NULL,
            created_by INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (course_id) REFERENCES courses(id),
            FOREIGN KEY (classroom_id) REFERENCES classrooms(id),
            FOREIGN KEY (created_by) REFERENCES users(id)
        )
        """
        
        try:
            cursor.execute(create_departments_table)
            cursor.execute(create_users_table)
            cursor.execute(create_classrooms_table)
            cursor.execute(create_courses_table)
            cursor.execute(create_programs_table)
            
            # Mevcut classroom tablosunu güncelle
            #self.update_classroom_table(cursor)
            
            self.connection.commit()
            print("Tablolar başarıyla oluşturuldu")
            
            # Varsayılan bölümleri ekle
            self.insert_default_departments()
            
        except Error as e:
            print(f"Tablo oluşturma hatası: {e}")
        finally:
            cursor.close()
    
    def update_classroom_table(self, cursor):
        """Mevcut classroom tablosunu yeni alanlarla güncelle"""
        try:
            # Yeni alanları ekle (eğer yoksa)
            alter_queries = [
                "ALTER TABLE classrooms ADD COLUMN IF NOT EXISTS classroom_code VARCHAR(20)",
                "ALTER TABLE classrooms ADD COLUMN IF NOT EXISTS row_count INT DEFAULT 0",
                "ALTER TABLE classrooms ADD COLUMN IF NOT EXISTS column_count INT DEFAULT 0", 
                "ALTER TABLE classrooms ADD COLUMN IF NOT EXISTS seat_layout VARCHAR(10) DEFAULT '1'"
            ]
            
            for query in alter_queries:
                cursor.execute(query)
            
            # classroom_code için unique constraint ekle (eğer yoksa)
            try:
                cursor.execute("ALTER TABLE classrooms ADD UNIQUE KEY unique_classroom_code (classroom_code)")
            except Error:
                pass  # Constraint zaten varsa hata vermesin
            
            print("Classroom tablosu güncellendi")
            
        except Error as e:
            print(f"Classroom tablosu güncelleme hatası: {e}")
    
    def insert_default_departments(self):
        """Varsayılan bölümleri ekle"""
        cursor = self.connection.cursor()
        
        departments = [
            'Bilgisayar Mühendisliği',
            'Yazılım Mühendisliği',
            'Elektrik Mühendisliği',
            'Elektronik Mühendisliği',
            'İnşaat Mühendisliği'
        ]
        
        for dept in departments:
            try:
                cursor.execute("INSERT IGNORE INTO departments (name) VALUES (%s)", (dept,))
            except Error as e:
                print(f"Bölüm ekleme hatası: {e}")
        
        self.connection.commit()
        cursor.close()
    
    def create_default_admin(self):
        """Varsayılan admin kullanıcısını oluştur"""
        cursor = self.connection.cursor()
        
        # Admin şifresi: admin123 (hash'lenmiş)
        admin_password = self.hash_password('admin123')
        
        try:
            cursor.execute("""
                INSERT IGNORE INTO users (name, email, password, user_type, department_id) 
                VALUES (%s, %s, %s, %s, %s)
            """, ('Admin', 'admin@university.edu', admin_password, 'admin', None))
            
            self.connection.commit()
            print("Varsayılan admin kullanıcısı oluşturuldu (email: admin@university.edu, şifre: admin123)")
            
        except Error as e:
            print(f"Admin kullanıcısı oluşturma hatası: {e}")
        finally:
            cursor.close()
    
    def hash_password(self, password):
        """Şifreyi hash'le"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password, hashed):
        """Şifreyi doğrula"""
        return self.hash_password(password) == hashed
    
    def authenticate_user(self, email, password):
        """Kullanıcı kimlik doğrulama"""
        cursor = self.connection.cursor(dictionary=True)
        
        try:
            cursor.execute("""
                SELECT u.*, d.name as department_name 
                FROM users u 
                LEFT JOIN departments d ON u.department_id = d.id 
                WHERE u.email = %s
            """, (email,))
            
            user = cursor.fetchone()
            
            if user and self.verify_password(password, user['password']):
                return user
            return None
            
        except Error as e:
            print(f"Kimlik doğrulama hatası: {e}")
            return None
        finally:
            cursor.close()
    
    def get_departments(self):
        """Tüm bölümleri getir"""
        cursor = self.connection.cursor(dictionary=True)
        
        try:
            cursor.execute("SELECT * FROM departments ORDER BY name")
            return cursor.fetchall()
        except Error as e:
            print(f"Bölüm listesi alma hatası: {e}")
            return []
        finally:
            cursor.close()
    
    def create_user(self, name, email, password, user_type, department_id):
        """Yeni kullanıcı oluştur"""
        cursor = self.connection.cursor()
        
        hashed_password = self.hash_password(password)
        
        try:
            cursor.execute("""
                INSERT INTO users (name, email, password, user_type, department_id) 
                VALUES (%s, %s, %s, %s, %s)
            """, (name, email, hashed_password, user_type, department_id))
            
            self.connection.commit()
            return True
            
        except Error as e:
            print(f"Kullanıcı oluşturma hatası: {e}")
            return False
        finally:
            cursor.close()
    
    def get_users(self, user_type=None):
        """Kullanıcıları getir"""
        cursor = self.connection.cursor(dictionary=True)
        
        try:
            if user_type:
                cursor.execute("""
                    SELECT u.*, d.name as department_name 
                    FROM users u 
                    LEFT JOIN departments d ON u.department_id = d.id 
                    WHERE u.user_type = %s
                    ORDER BY u.name
                """, (user_type,))
            else:
                cursor.execute("""
                    SELECT u.*, d.name as department_name 
                    FROM users u 
                    LEFT JOIN departments d ON u.department_id = d.id 
                    ORDER BY u.name
                """)
            
            return cursor.fetchall()
            
        except Error as e:
            print(f"Kullanıcı listesi alma hatası: {e}")
            return []
        finally:
            cursor.close()
    
    def close_connection(self):
        """Veritabanı bağlantısını kapat"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("MySQL bağlantısı kapatıldı")
