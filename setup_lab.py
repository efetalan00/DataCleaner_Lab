import os

def build():
    folders = ["data", "docs", "docs/scripts", "backups"]
    for f in folders: os.makedirs(f, exist_ok=True)

    files = {
        "requirements.txt": "pandas",
        "data/raw.csv": "id,isim,not,sehir\n1,Efe,100,Sumy\n2,Ali,,Ankara\n3,Veli,85,Istanbul",
        "main.py": "import pandas as pd\nimport os\n\ndef clean():\n    df = pd.read_csv('data/raw.csv')\n    df.dropna().to_csv('data/clean.csv', index=False)\n    print('Veri temizlendi ve data/clean.csv oluşturuldu.')\n\nif __name__ == '__main__': clean()",
        "docs/scripts/backup.py": "import shutil, os, datetime\n\ndef do_backup():\n    os.makedirs('backups', exist_ok=True)\n    ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')\n    shutil.make_archive(f'backups/backup_{ts}', 'zip', 'data')\n    print(f'Yedekleme başarılı: backup_{ts}.zip')\n\nif __name__ == '__main__': do_backup()",
        "README.md": "# Geliştirici Rehberi\n1. `pip install pandas` çalıştırın.\n2. `python main.py` ile sistemi başlatın.",
        "docs/deployment.md": "# Dağıtım (Deployment)\nMin: 1GB RAM, Python 3.8+\nKurulum: pip install -r requirements.txt",
        "docs/update.md": "# Güncelleme\n`git pull` komutunu kullanın. Hata olursa `git checkout` ile geri dönün.",
        "docs/backup.md": "# Yedekleme\n`docs/scripts/backup.py` scripti ile günlük yedek alınır."
    }

    for path, content in files.items():
        with open(path, "w", encoding="utf-8") as f: f.write(content)
    print("Sistem hazır!")

if __name__ == "__main__": build()