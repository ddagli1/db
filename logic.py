import sqlite3
from typing import List, Tuple, Optional

class DatabaseManager:
    def __init__(self, db_name: str = "database.db"):
        self.db_name = db_name
        self.conn: Optional[sqlite3.Connection] = None
        self.cursor: Optional[sqlite3.Cursor] = None
        # İlk açılışta tabloyu oluştur
        self.create_table()

    def connect(self):
        """Veritabanı bağlantısını kurar ve cursor oluşturur."""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()

    def disconnect(self):
        """Bağlantıyı kaydeder ve kapatır."""
        if self.conn:
            self.conn.commit()
            self.conn.close()
        self.cursor = None
        self.conn = None

    def create_table(self):
        """Tabloyu görseldeki sütunlara göre hazırlar."""
        self.connect()
        if self.cursor:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS sorular (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    soru TEXT NOT NULL,
                    a TEXT NOT NULL,
                    b TEXT NOT NULL,
                    cevap TEXT NOT NULL
                )
            ''')
        self.disconnect()

    def soru_ekle(self, soru: str, a: str, b: str, cevap: str):
        """Yeni bir soru ekler."""
        self.connect()
        if self.cursor:
            query = "INSERT INTO sorular (soru, a, b, cevap) VALUES (?, ?, ?, ?)"
            self.cursor.execute(query, (soru, a, b, cevap))
        self.disconnect()

    def tum_sorulari_getir(self) -> List[Tuple]:
        """Tüm soruları liste olarak döndürür. Pylance hatası burada çözüldü."""
        self.connect()
        veriler = []
        
        # 'if self.cursor' kontrolü Pylance'ın "None olabilir" uyarısını durdurur
        if self.cursor:
            self.cursor.execute("SELECT * FROM sorular")
            veriler = self.cursor.fetchall()
        
        self.disconnect()
        return veriler

# --- KULLANIM ÖRNEĞİ (Test etmek için) ---
if __name__ == "__main__":
    db = DatabaseManager()

    # Örnek veri ekleme
    db.soru_ekle("Python bir programlama dili midir?", "Evet", "Hayır", "Evet")
    db.soru_ekle("Görseldeki veri: 'bla bla bla'", "x", "y", "x")

    # Verileri çekme ve ekrana basma
    sorular = db.tum_sorulari_getir()
    
    print(f"\n{'ID':<5} | {'Soru':<30} | {'A':<10} | {'B':<10} | {'Cevap'}")
    print("-" * 70)
    for s in sorular:
        print(f"{s[0]:<5} | {s[1]:<30} | {s[2]:<10} | {s[3]:<10} | {s[4]}")
