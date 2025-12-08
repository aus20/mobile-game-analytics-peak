import pandas as pd
from sqlalchemy import create_engine, text
import os
import time

# 1. Veritabanı Bağlantı Bilgileri (docker-compose ile uyumlu)
DB_USER = 'peak_user'
DB_PASS = 'peak_password'
DB_HOST = 'localhost'
DB_PORT = '5470'
DB_NAME = 'peak_db'

# Bağlantı motorunu oluştur
engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

# 2. Dosya ve Tablo Eşleştirmeleri
files_to_tables = {
    'exchange_rates.csv': 'exchange_rates',
    'install.csv': 'installs',
    'cost.csv': 'ad_costs',
    'purchase.csv': 'purchases',
    'level_end.csv': 'level_ends'  # Bu dosya özel muamele görecek
}

data_path = 'data'  # CSV'lerin olduğu klasör

def import_level_end_expert(file_path, engine):
    """
    2.6 GB'lık level_end.csv dosyası için özel optimize edilmiş yükleme fonksiyonu.
    Pandas yerine doğrudan PostgreSQL COPY protokolünü kullanır.
    """
    print(f"🚀 level_ends tablosu 'Expert Mode' (COPY) ile yükleniyor...")
    
    # ADIM 1: Tabloyu doğru veri tipleriyle sıfırdan oluştur (Schema Enforcement)
    # Pandas'a bırakmıyoruz, veri tiplerini garantiye alıyoruz.
    create_table_sql = """
    DROP TABLE IF EXISTS level_ends;
    CREATE TABLE level_ends (
        timestamp TIMESTAMP,
        user_id TEXT,
        level INTEGER,
        result INTEGER
    );
    """
    
    try:
        with engine.connect() as conn:
            conn.execute(text(create_table_sql))
            conn.commit()
        print("✅ Tablo şeması (Schema) doğru tiplerle oluşturuldu.")
    except Exception as e:
        print(f"❌ Tablo oluşturma hatası: {e}")
        return

    # ADIM 2: COPY komutu ile ışık hızında yükleme
    try:
        print("⚡ Veri akıtılıyor (Bu işlem en hızlısıdır)...")
        raw_conn = engine.raw_connection()
        cur = raw_conn.cursor()
        
        with open(file_path, 'r', encoding='utf-8') as f:
            # CSV Header'ını veritabanına veri olarak basmamak için 'HEADER' parametresi şart
            sql_copy = "COPY level_ends FROM STDIN WITH CSV HEADER DELIMITER ','"
            cur.copy_expert(sql_copy, f)
            
        raw_conn.commit()
        cur.close()
        raw_conn.close()
        print("🎉 level_end verisi başarıyla yüklendi!")
        
    except Exception as e:
        print(f"❌ COPY işlemi başarısız: {e}")

def import_standard_file(file_path, table_name, engine):
    """
    Standart (küçük) dosyalar için Pandas kullanan yükleme fonksiyonu.
    """
    print(f"⏳ {table_name} okunuyor...")
    df = pd.read_csv(file_path)
    
    # Tarih formatlarını düzelt (SQL'in anlaması için)
    for col in df.columns:
        if 'time' in col or 'date' in col:
            df[col] = pd.to_datetime(df[col])

    # Veritabanına yaz
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print(f"✅ {table_name} başarıyla oluşturuldu! ({len(df)} satır)")

def load_data():
    print("🚀 ETL Süreci Başlıyor...")
    print(f"📂 Veri Kaynağı: {data_path}")
    print("-" * 40)
    
    for filename, table_name in files_to_tables.items():
        file_path = os.path.join(data_path, filename)
        
        if os.path.exists(file_path):
            start_time = time.time()
            
            # Eğer dosya level_end.csv ise özel fonksiyonu çağır
            if filename == 'level_end.csv':
                import_level_end_expert(file_path, engine)
            else:
                import_standard_file(file_path, table_name, engine)
                
            elapsed = time.time() - start_time
            print(f"⏱️ Geçen süre: {elapsed:.2f} sn")
            print("-" * 40)
        else:
            print(f"⚠️ HATA: {filename} dosyası bulunamadı!")

    print("🏁 Tüm veri yükleme işlemleri tamamlandı!")

if __name__ == "__main__":
    load_data()