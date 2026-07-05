from pathlib import Path
from datetime import datetime
import wave
import sys

from piper import PiperVoice


class TTSEngine:

    def __init__(self):

        # Якщо запущено як EXE
        if getattr(sys, "frozen", False):
            self.base_dir = Path(sys._MEIPASS)
            self.output_dir = Path(sys.executable).parent / "output"

        # Якщо запущено як Python
        else:
            self.base_dir = Path(__file__).resolve().parent
            self.output_dir = self.base_dir / "output"

        self.model_path = (
            self.base_dir
            / "piper"
            / "voices"
            / "uk_UA-mykyta-high.onnx"
        )

        self.output_dir.mkdir(exist_ok=True)

        print(f"Папка моделі: {self.base_dir}")
        print(f"Файл моделі: {self.model_path}")

        self.voice = PiperVoice.load(str(self.model_path))

        print("Piper готовий.")

    def synthesize(self, text, filename=None):

        if filename:
            filename = filename.strip()

            if not filename.lower().endswith(".wav"):
                filename += ".wav"

        else:
            filename = datetime.now().strftime(
                "tts_%Y-%m-%d_%H-%M-%S.wav"
            )

        output_file = self.output_dir / filename

        with wave.open(str(output_file), "wb") as wav_file:
            self.voice.synthesize_wav(text, wav_file)

        return output_file