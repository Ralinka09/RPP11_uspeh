"""Създаване и пускане на MP3 файл с българска реч."""

from io import BytesIO
import os
from pathlib import Path
import subprocess
import sys

from gtts import gTTS


def create_audio(names):
    """Приема списък с имена, създава imenata.mp3 и връща пътя до него."""
    if not names:
        raise ValueError("Подай поне едно име.")

    output = Path(__file__).with_name("imenata.mp3")
    text = "С най-висок среден успех. " + ". ".join(names) + "."
    recording = BytesIO()
    gTTS(text=text, lang="bg", timeout=15).write_to_fp(recording)
    output.write_bytes(recording.getvalue())
    return output


def play_audio(path):
    """Пуска MP3 файла с плейъра на компютъра."""
    if sys.platform == "win32":
        os.startfile(path)
    elif sys.platform == "darwin":
        subprocess.run(["afplay", str(path)], check=True)
    else:
        subprocess.run(["xdg-open", str(path)], check=True)
