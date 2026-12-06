import csv
from pathlib import Path

from audio import create_audio, play_audio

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

    results = []

    for student in students:
        grades = [int(student[subject]) for subject in SUBJECTS]
        average = sum(grades) / len(grades)
        results.append((student, average))
        print(
            f'{student["Клас"]} - {student["Име"]}: '
            f'{average:.2f}'
        )

    highest_average = max(average for _, average in results)
    top_students = [
        student
        for student, average in results
        if average == highest_average
    ]

    print(f"\nНай-висок успех: {highest_average:.2f}")
    print("Ученици:")
    for student in top_students:
        print(f'{student["Клас"]} - {student["Име"]}')

    top_names = [student["Име"] for student in top_students]
    audio_path = create_audio(top_names)
    play_audio(audio_path)


if __name__ == "__main__":
    main()
