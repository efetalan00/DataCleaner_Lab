import shutil
import os
from datetime import datetime


def створити_резервну_копію():
    # 1. Scriptin olduğu yerin 2 kat üstüne çık (Ana dizine ulaş)
    поточний_шлях = os.path.dirname(os.path.abspath(__file__))
    корінь_проєкту = os.path.dirname(os.path.dirname(поточний_шлях))

    # 2. Çalışma dizinini ana klasör yap
    os.chdir(корінь_проєкту)

    джерело = "data"
    папка_бекапів = "backups"

    if not os.path.exists(джерело):
        print(f"Помилка: Папку '{джерело}' не знайдено у {os.getcwd()}")
        return

    if not os.path.exists(папка_бекапів):
        os.makedirs(папка_бекапів)

    мітка_часу = datetime.now().strftime("%Y%m%d_%H%M%S")
    назва_архіву = f"{папка_бекапів}/backup_{мітка_часу}"

    # 3. Створення ZIP-архіву
    shutil.make_archive(назва_архіву, 'zip', джерело)
    print(f"Резервне копіювання завершено успішно!")
    print(f"Файл збережено у: {назва_архіву}.zip")


if __name__ == "__main__":
    створити_резервну_копію()