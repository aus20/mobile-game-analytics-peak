import pandas as pd
from sqlalchemy import create_engine, text
import os
import time
import gdown

# ---------------------------------------------------------
# AYARLAR VE SABİTLER
# ---------------------------------------------------------
DB_USER = 'peak_user'
DB_PASS = 'peak_password'
DB_HOST = 'localhost'
DB_PORT = '5470'
DB_NAME = 'peak_db'

# SENİN VERDİĞİN YENİ KLASÖR LİNKİ
DRIVE_FOLDER_URL = 'https://drive.google.com/drive/u/0/folders/1YKKIUKNcGHXIXswIzp7-bpCoeYmvctd2'

DATA_DIR = 'data'

engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

files_to_tables = {
    'exchange_rates.csv': 'exchange_rates',
    'install.csv': 'installs',
    'advertising_cost.csv': 'ad_costs',
    'purchase.csv': 'purchases',
    'level_end.csv': 'level_ends'
}

# ---------------------------------------------------------
# 1. VERİ İNDİRME (KLASÖR MODU)
# ---------------------------------------------------------
def download_data_from_drive():
    """Google Drive klasöründen tüm CSV'leri indirir."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    # Eğer level_end.csv zaten varsa indirmeyi pas geç (Zaman kazancı)
    if os.path.exists(os.path.join(DATA_DIR, 'level_end.csv')):
        print("Veriler klasörde zaten mevcut, indirme atlanıyor.")
        return

    print(f"Google Drive Klasörü indiriliyor: {DRIVE_FOLDER_URL}")
    print("   (Büyük dosyalar için biraz zaman alabilir, lütfen bekleyin...)")
    
    # gdown.download_folder fonksiyonu klasör linkiyle çalışır
    gdown.download_folder(url=DRIVE_FOLDER_URL, output=DATA_DIR, quiet=False, use_cookies=False)
    
    print("İndirme tamamlandı!")

# ---------------------------------------------------------
# 2. VERİTABANI YÜKLEME FONKSİYONLARI
# ---------------------------------------------------------
def import_level_end_expert(file_path):
    print(f"level_ends tablosu 'Expert Mode' (COPY) ile yükleniyor...")
    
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
            
        print("⚡ Veri akıtılıyor (COPY)...")
        raw_conn = engine.raw_connection()
        cur = raw_conn.cursor()
        with open(file_path, 'r', encoding='utf-8') as f:
            sql_copy = "COPY level_ends FROM STDIN WITH CSV HEADER DELIMITER ','"
            cur.copy_expert(sql_copy, f)
        raw_conn.commit()
        cur.close()
        raw_conn.close()
        print("level_ends verisi yüklendi!")
    except Exception as e:
        print(f"Hata: {e}")

def import_standard_file(file_path, table_name):
    print(f"{table_name} okunuyor...")
    df = pd.read_csv(file_path)
    for col in df.columns:
        if 'time' in col or 'date' in col:
            df[col] = pd.to_datetime(df[col])
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print(f"{table_name} tamamlandı!")

# ---------------------------------------------------------
# ANA AKIŞ
# ---------------------------------------------------------
def main():
    # 1. Önce klasörü indir
    download_data_from_drive()
    
    print("-" * 40)
    print("Veritabanına Yükleme Başlıyor...")
    
    # 2. Sonra yükle
    for filename, table_name in files_to_tables.items():
        file_path = os.path.join(DATA_DIR, filename)
        
        # Dosya var mı kontrolü
        if os.path.exists(file_path):
            start = time.time()
            if filename == 'level_end.csv':
                import_level_end_expert(file_path)
            else:
                import_standard_file(file_path, table_name)
            print(f" Süre: {time.time() - start:.2f} sn")
            print("-" * 40)
        else:
            print(f"{filename} klasörde bulunamadı! İndirme eksik olabilir.")

if __name__ == "__main__":
    main()