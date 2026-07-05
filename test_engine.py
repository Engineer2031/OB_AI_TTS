from engine import TTSEngine

tts = TTSEngine()

file = tts.synthesize(
    "Бо так Бог полюбив світ."
)

print(file)