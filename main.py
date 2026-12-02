import csv
from pathlib import Path

# CSV с измислените оценки за упражнението:
# https://drive.google.com/file/d/1k76KkRz9iKRKrxuvGJ0Hk-kSg-smFhUf/view?usp=drivesdk

CSV_FILE = Path(__file__).with_name("ocenki.csv")
SUBJECTS = ["Математика", "БЕЛ", "Програмиране"]


def main():
    if not CSV_FILE.is_file():
        print("Свали ocenki.csv от връзката в main.py и го сложи до този файл.")
        return

    with CSV_FILE.open(encoding="utf-8-sig", newline="") as source:
        students = list(csv.DictReader(source))
    print(f"Заредени ученици: {len(students)}")

    # 1. За всеки ученик преобразувай трите оценки в числа и пресметни средния успех.
    # 2. Покажи класа, името и средния успех на всеки ученик.
    # 3. Намери най-високия успех. Кои редове имат точно тази стойност?
    # 4. Подай имената от тези редове на create_audio() от audio.py.
    #    Пусни върнатия MP3 файл с play_audio().


if __name__ == "__main__":
    main()
