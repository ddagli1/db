import sqlite3

class DatabaseManager:
    def __init__(self, db_name="bilgi_yarismasi.db"):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        # Başlatıldığında tabloyu otomatik oluşturur
        self.create_table()

    def connect(self):
        """Veritabanı bağlantısını açar."""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()

    def disconnect(self):
        """Bağlantıyı güvenli bir şekilde kapatır."""
        if self.conn:
            self.conn.commit()
            self.conn.close()

    def create_table(self):
        """Görseldeki id, soru, a, b, cevap yapısını oluşturur."""
        self.connect()
        query = '''
            CREATE TABLE IF NOT EXISTS sorular (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                soru TEXT NOT NULL,
                a TEXT NOT NULL,
                b TEXT NOT NULL,
                cevap TEXT NOT NULL
            )
        '''
        self.cursor.execute(query)
        self.disconnect()

    def soru_ekle(self, soru, a, b, cevap):
        """Yeni bir soru kaydı oluşturur."""
        self.connect()
        query = "INSERT INTO sorular (soru, a, b, cevap) VALUES (?, ?, ?, ?)"
        self.cursor.execute(query, (soru, a, b, cevap))
        self.disconnect()
        print(f"Soru eklendi: {soru[:20]}...")

    def tum_sorulari_getir(self):
        """Tablodaki tüm verileri liste olarak döndürür."""
        self.connect()
        self.cursor.execute("SELECT * FROM sorular")
        veriler = self.cursor.fetchall()
        self.disconnect()
        return veriler

# --- KULLANIM ÖRNEĞİ ---
if __name__ == "__main__":
    db = DatabaseManager()

    # Görseldeki veriyi ekleyelim
    db.soru_ekle("bla bla bla", "x", "y", "x")
    
    # Başka bir örnek ekleyelim
    db.soru_ekle("Gökyüzü ne renktir?", "Mavi", "Yeşil", "Mavi")

    # Verileri okuyalım
    soru_listesi = db.tum_sorulari_getir()
    
    print("\n--- Veritabanındaki Kayıtlar ---")
    for s in soru_listesi:
        print(f"ID: {s[0]} | Soru: {s[1]} | A: {s[2]} | B: {s[3]} | Cevap: {s[4]}")
